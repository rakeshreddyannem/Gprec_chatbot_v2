import os
import re
import sqlite3
import time
import pickle
import requests
from pathlib import Path
from typing import List, Dict, Any, Optional

try:
    import numpy as np
except ImportError:
    np = None

# Import config first so offline HuggingFace environment flags apply before model imports
import config
from database.manager import DatabaseManager
from database.college_knowledge import (
    lookup_institutional_knowledge,
    COLLEGE_OVERVIEW,
    BRANCHES_DATA,
    CAMPUS_LOCATIONS,
)

EMBEDDINGS_AVAILABLE = False
faiss = None
SentenceTransformer = None
if not getattr(config, "LIGHTWEIGHT_RAG", False):
    try:
        import faiss
        from sentence_transformers import SentenceTransformer
        EMBEDDINGS_AVAILABLE = True
    except ImportError:
        pass

try:
    from rank_bm25 import BM25Okapi
except ImportError:
    BM25Okapi = None

try:
    from google import genai
    from google.genai import types
except ImportError:
    genai = None

try:
    import google.generativeai as legacy_genai
except ImportError:
    legacy_genai = None

COLLEGE_QUERY_SIGNALS = {
    "gprec", "pulla reddy", "kurnool", "jntua", "r20", "r23", "autonomous",
    "circular", "notice", "notices", "fee", "fees", "deadline", "hall ticket",
    "mid exam", "sessional", "timetable", "time table", "hostel", "mess",
    "library", "tpo", "placement", "hostel", "attendance", "condonation",
    "syllabus", "regulation", "credits", "hod", "principal", "campus",
    "block", "notes", "pdf", "semester", "sem"
}

OPENROUTER_FALLBACK_MODELS = [
    "openrouter/free",
    "meta-llama/llama-3.3-70b-instruct:free",
    "google/gemma-3-27b-it:free",
    "mistralai/mistral-small-3.1-24b-instruct:free",
    "qwen/qwen-2.5-72b-instruct:free",
]

class RAGEngine:
    def __init__(self):
        self.embedder = None
        self.dimension = 384
        if EMBEDDINGS_AVAILABLE and SentenceTransformer and not getattr(config, "LIGHTWEIGHT_RAG", False):
            try:
                print(f"[RAG] Loading embedding model: {config.EMBEDDING_MODEL_NAME}...")
                self.embedder = SentenceTransformer(config.EMBEDDING_MODEL_NAME)
                self.dimension = getattr(self.embedder, 'get_embedding_dimension', self.embedder.get_sentence_embedding_dimension)()
            except Exception as e:
                print(f"[RAG] Warning loading embedding model: {e}")
        else:
            print("[RAG] Running in High-Speed Ultra-Lightweight mode (BM25 + Institutional Knowledge Base).")

        # Load FAISS Index & Metadata (or disk-backed SQLite FTS5 in low-RAM lightweight mode)
        self.index_path = config.FAISS_INDEX_PATH
        self.meta_path = config.FAISS_METADATA_PATH
        self.fts_path = Path(getattr(config, "RAG_FTS_PATH", config.VECTORSTORE_DIR / "rag_fts.db"))
        self.index = None
        self.metadata = []
        self.bm25 = None
        self.use_fts = False
        self._load_vectorstore()

        # Database manager for direct academic and subject notes retrieval
        self.db = DatabaseManager()

        # Configure Google Gemini Client (supports both google.genai and google.generativeai)
        self.gemini_client = None
        self.legacy_gemini_model = None
        if config.GEMINI_API_KEY:
            if genai:
                try:
                    self.gemini_client = genai.Client(api_key=config.GEMINI_API_KEY)
                except Exception as e:
                    print(f"[RAG] Warning initializing Gemini client: {e}")
            elif legacy_genai:
                try:
                    legacy_genai.configure(api_key=config.GEMINI_API_KEY)
                    self.legacy_gemini_model = legacy_genai.GenerativeModel(config.GEMINI_MODEL)
                except Exception as e:
                    print(f"[RAG] Warning initializing legacy Gemini client: {e}")

    def _load_vectorstore(self):
        # In cloud / lightweight mode (or when sentence-transformers/faiss aren't installed),
        # query disk-backed SQLite FTS5 directly to keep container RAM < 100 MB.
        if (not self.embedder or not EMBEDDINGS_AVAILABLE or getattr(config, "LIGHTWEIGHT_RAG", False)) and self.fts_path.exists():
            self.use_fts = True
            print(f"[RAG] Running in Low-RAM SQLite FTS5 mode ({self.fts_path.name}).")
            return

        if self.meta_path.exists():
            print(f"[RAG] Loading metadata from {self.meta_path}...")
            with open(self.meta_path, 'rb') as f:
                self.metadata = pickle.load(f)

            # Build BM25 index over chunk contents
            if BM25Okapi:
                corpus = [doc.get("content", "").lower().split() for doc in self.metadata]
                self.bm25 = BM25Okapi(corpus) if corpus else None

            if EMBEDDINGS_AVAILABLE and faiss and self.index_path.exists():
                try:
                    self.index = faiss.read_index(str(self.index_path))
                    print(f"[RAG] Vectorstore loaded: {self.index.ntotal} vectors, {len(self.metadata)} chunks.")
                except Exception as e:
                    print(f"[RAG] Warning reading FAISS index: {e}")
            else:
                print(f"[RAG] Fast BM25 corpus loaded: {len(self.metadata)} chunks ready.")
        else:
            print("[RAG] No metadata found; initializing empty vectorstore.")
            self.metadata = []
            self.bm25 = None

    def _retrieve_fts(self, query: str, top_k: int) -> List[Dict[str, Any]]:
        """Query the disk-backed SQLite FTS5 index with BM25 ranking."""
        stopwords = {"the", "is", "are", "was", "were", "in", "on", "at", "of", "to", "for", "and", "or", "a", "an", "what", "how", "when", "where", "who", "tell", "me", "about"}
        raw_tokens = re.findall(r'[a-zA-Z0-9]+', query.lower())
        tokens = [t for t in raw_tokens if len(t) >= 2 and t not in stopwords]
        if not tokens:
            tokens = [t for t in raw_tokens if t]
        if not tokens:
            return []

        fts_query = " OR ".join(f'"{t}"' for t in tokens[:10])
        conn = sqlite3.connect(str(self.fts_path), timeout=15.0)
        conn.row_factory = sqlite3.Row
        try:
            rows = conn.execute(
                """
                SELECT c.chunk_id, c.source_url, c.title, c.category, c.department,
                       c.published_date, c.content, bm25(chunks_fts) AS rank_score
                FROM chunks_fts
                JOIN chunks c ON chunks_fts.rowid = c.id
                WHERE chunks_fts MATCH ?
                ORDER BY rank_score ASC
                LIMIT ?
                """,
                (fts_query, top_k),
            ).fetchall()
        except Exception as e:
            print(f"[RAG] FTS5 search note: {e}")
            return []
        finally:
            conn.close()

        if not rows:
            return []
        max_abs = max(abs(float(r["rank_score"] or 0.0)) for r in rows) or 1.0
        results = []
        for r in rows:
            item = dict(r)
            raw_rank = abs(float(item.pop("rank_score", 0.0) or 0.0))
            item["similarity_score"] = round(min(1.0, raw_rank / max_abs), 4)
            results.append(item)
        return results

    def retrieve(self, query: str, top_k: int = config.TOP_K) -> List[Dict[str, Any]]:
        if self.use_fts:
            return self._retrieve_fts(query, top_k)

        if not self.metadata:
            return []

        # 1. Dense Semantic Search (if available)
        dense_scores = {}
        if self.embedder and self.index and self.index.ntotal > 0:
            try:
                q_emb = self.embedder.encode(query, convert_to_numpy=True)
                if len(q_emb.shape) == 1:
                    q_emb = np.expand_dims(q_emb, axis=0)

                fetch_count = min(top_k * 3, self.index.ntotal)
                distances, indices = self.index.search(q_emb, fetch_count)
                for rank, idx in enumerate(indices[0]):
                    if idx < len(self.metadata):
                        dense_scores[idx] = 1.0 / (1.0 + float(distances[0][rank]))
            except Exception as e:
                print(f"[RAG] Dense search note: {e}")

        # 2. BM25 Lexical Keyword Search
        bm25_scores = {}
        if self.bm25:
            tokens = query.lower().split()
            scores = self.bm25.get_scores(tokens)
            max_s = max(scores) if len(scores) > 0 and max(scores) > 0 else 1.0
            for idx, s in enumerate(scores):
                if s > 0:
                    bm25_scores[idx] = float(s) / max_s

        # 3. Hybrid / Fallback Merge
        all_ids = set(dense_scores.keys()).union(set(bm25_scores.keys()))
        combined = []
        for idx in all_ids:
            s_dense = dense_scores.get(idx, 0.0)
            s_bm25 = bm25_scores.get(idx, 0.0)
            if dense_scores:
                final_score = (config.HYBRID_SEMANTIC_WEIGHT * s_dense) + (config.HYBRID_BM25_WEIGHT * s_bm25)
            else:
                final_score = s_bm25
            meta = dict(self.metadata[idx])
            meta["similarity_score"] = round(final_score, 4)
            combined.append(meta)

        combined.sort(key=lambda x: x["similarity_score"], reverse=True)
        return combined[:top_k]

    @staticmethod
    def _is_college_query(query: str, subject: Optional[str] = None) -> bool:
        if subject and subject.strip():
            return True
        q_lower = query.lower()
        return any(
            re.search(r'\b' + re.escape(sig) + r'\b', q_lower)
            for sig in COLLEGE_QUERY_SIGNALS
        )

    def _build_system_prompt(self, study_mode: bool, subject: Optional[str], context_text: str) -> str:
        subject_note = f"\nThe student is currently focusing on the subject: **{subject}**." if subject else ""
        mode_instruction = (
            "STUDY MODE IS ON: Act as an expert, patient university tutor. Provide thorough, "
            "well-structured explanations, clear step-by-step derivations, intuitive analogies, "
            "worked examples, key formulas, and exam-oriented takeaways."
            if study_mode else
            "Respond naturally, thoughtfully, and clearly like a top-tier conversational AI assistant "
            "(similar to Gemini, ChatGPT, or Claude). Match your depth and tone to what the user asks — "
            "be concise for quick questions or greetings, and comprehensive with clear headings, bullet points, "
            "tables, or fenced code blocks for technical, academic, coding, or analytical questions."
        )

        context_section = (
            f"\n\nVERIFIED GPREC COLLEGE CONTEXT (use this authoritatively for GPREC-specific facts, circulars, dates, notes, and campus info):\n{context_text}"
            if context_text.strip()
            else "\n\nVERIFIED GPREC COLLEGE CONTEXT: No specific college circular or PDF matched this query."
        )

        return f"""You are **GPREC AI**, an intelligent, helpful, and conversational AI assistant built for students and faculty at **G. Pulla Reddy Engineering College (Autonomous), Kurnool**.{subject_note}

{mode_instruction}

CORE GUIDELINES:
1. **General, Technical, Coding, Math, Academic & Everyday Queries**: Answer directly, accurately, and helpfully using your full knowledge! Write clean code, explain engineering concepts, solve problems step by step, help with interview prep, or chat naturally. NEVER refuse general or technical questions just because they are not inside college documents.
2. **GPREC-Specific Administrative Facts** (specific exam schedules, official fee deadlines, circular numbers, college rules, faculty/campus locations): Ground your answer in the Verified GPREC College Context below whenever provided. If the user asks for a specific latest GPREC circular, date, or fee notice that is NOT present in the Verified Context, clearly say you don't have that exact latest official circular in your records and suggest checking the **Notices** tab or the respective office—never fabricate fake dates or circular numbers.
3. **Conversation Continuity**: Pay attention to the prior conversation messages so follow-ups ("explain simpler", "give an example", "write code for that", "what about unit 2?") flow naturally.
4. **Formatting**: Use clean, readable GitHub-flavored Markdown (headings, bullet lists, numbered steps, tables, and fenced code blocks with language identifiers where helpful).{context_section}"""

    def _call_llm(self, messages: List[Dict[str, str]], temperature: float = 0.65) -> tuple[Optional[str], str]:
        # 1. Try Gemini if configured as primary
        if config.LLM_PROVIDER == "gemini" and (self.gemini_client or self.legacy_gemini_model):
            try:
                system_msg = next((m["content"] for m in messages if m["role"] == "system"), "")
                convo_lines = []
                for m in messages:
                    if m["role"] == "system":
                        continue
                    prefix = "User" if m["role"] == "user" else "Assistant"
                    convo_lines.append(f"{prefix}: {m['content']}")
                full_prompt = f"{system_msg}\n\n" + "\n\n".join(convo_lines) + "\n\nAssistant:"

                if self.gemini_client:
                    response = self.gemini_client.models.generate_content(
                        model=config.GEMINI_MODEL,
                        contents=full_prompt,
                    )
                    text = (response.text or "").strip()
                    if text:
                        return text, f"gemini/{config.GEMINI_MODEL}"
                elif self.legacy_gemini_model:
                    response = self.legacy_gemini_model.generate_content(full_prompt)
                    text = (getattr(response, "text", "") or "").strip()
                    if text:
                        return text, f"gemini/{config.GEMINI_MODEL}"
            except Exception as e:
                print(f"[RAG] Gemini error: {e}")

        # 2. Try OpenRouter (with automatic free-model fallbacks if primary fails/rate-limits)
        if config.OPENROUTER_API_KEY:
            candidates = [config.OPENROUTER_MODEL]
            for m in OPENROUTER_FALLBACK_MODELS:
                if m not in candidates:
                    candidates.append(m)

            headers = {
                "Authorization": f"Bearer {config.OPENROUTER_API_KEY}",
                "Content-Type": "application/json",
                "HTTP-Referer": "https://gprec-ai-assistant.local",
                "X-Title": "GPREC AI Student Assistant",
            }
            for model_name in candidates:
                try:
                    payload = {
                        "model": model_name,
                        "messages": messages,
                        "temperature": temperature,
                        "max_tokens": 2048,
                    }
                    r = requests.post(
                        "https://openrouter.ai/api/v1/chat/completions",
                        headers=headers,
                        json=payload,
                        timeout=40,
                    )
                    if r.status_code == 200:
                        data = r.json()
                        choices = data.get("choices") or []
                        if choices:
                            content = (choices[0].get("message", {}).get("content") or "").strip()
                            if content:
                                used_model = data.get("model") or model_name
                                return content, f"openrouter/{used_model}"
                    else:
                        print(f"[RAG] OpenRouter {model_name} HTTP {r.status_code}: {r.text[:160]}")
                except Exception as e:
                    print(f"[RAG] OpenRouter {model_name} connection error: {e}")

        return None, "offline-fallback"

    def answer(
        self,
        query: str,
        study_mode: bool = False,
        subject: Optional[str] = None,
        history: Optional[List[Dict[str, str]]] = None,
    ) -> Dict[str, Any]:
        t0 = time.perf_counter()

        # 1. Authoritative Institutional & Procedural Knowledge Check (exact intent only)
        inst_match = lookup_institutional_knowledge(query)
        if inst_match and not study_mode:
            return {
                "query": query,
                "answer": inst_match["answer"],
                "sources": inst_match.get("sources", []),
                "confidence": 1.0,
                "processing_time": round(time.perf_counter() - t0, 3),
                "study_mode": False,
                "llm_used": "Verified GPREC Knowledge Base"
            }

        # Use recent user message context for retrieval when handling short follow-ups
        retrieval_query = query
        if history and len(query.split()) <= 6:
            prev_users = [h.get("content", "") for h in history if h.get("role") == "user" and h.get("content")]
            if prev_users:
                retrieval_query = f"{prev_users[-1]} {query}"

        is_college_q = self._is_college_query(retrieval_query, subject=subject)
        retrieved_chunks = self.retrieve(retrieval_query, top_k=config.TOP_K) if is_college_q else []

        # Build Context & Sources (only attach college sources when actually relevant)
        context_blocks = []
        sources = []
        seen_urls = set()

        # Include verified college overview if query mentions GPREC / college / campus
        q_lower = retrieval_query.lower()
        if any(k in q_lower for k in ("gprec", "pulla reddy", "college", "campus", "branch", "department")):
            ug_list = ", ".join(f"{b['code']} ({b['name']})" for b in BRANCHES_DATA["ug_branches"])
            blocks_list = "\n".join(f"- {loc['title']}: {loc['block']} ({loc['maps_url']})" for loc in CAMPUS_LOCATIONS.values())
            context_blocks.append(
                f"--- GPREC Verified Institution Overview ---\n"
                f"Name: {COLLEGE_OVERVIEW['name']}, Est. {COLLEGE_OVERVIEW['established']}, {COLLEGE_OVERVIEW['location']}\n"
                f"Affiliation & Accreditation: {COLLEGE_OVERVIEW['affiliation']}; {COLLEGE_OVERVIEW['accreditation']}\n"
                f"UG B.Tech Branches (9): {ug_list}\n"
                f"Campus Blocks:\n{blocks_list}"
            )

        # Check for matching official subject notes PDFs in knowledge base
        search_term = f"{subject} {query}" if subject else query
        notes_matches = self.db.search_subject_notes(search_term, subject=subject, limit=5)
        if notes_matches:
            notes_lines = ["--- Official Subject Notes PDFs Available in College Records: ---"]
            for note in notes_matches:
                dl_url = f"/api/academics/notes/download/{note['id']}"
                notes_lines.append(
                    f"• {note['course_title']} (Unit {note['unit_number']}: {note['title']}) | File: {note['filename']} | Download: {dl_url}"
                )
                if dl_url not in seen_urls:
                    seen_urls.add(dl_url)
                    sources.append({
                        "title": f"PDF: {note['course_title']} - {note['filename']}",
                        "url": dl_url
                    })
            context_blocks.append("\n".join(notes_lines))

        # Check relevant active college notices/circulars from SQLite
        notice_matches = self.db.search_relevant_notices(retrieval_query, limit=4) if is_college_q else []
        for n in notice_matches:
            n_title = n.get("title") or "GPREC Notice"
            n_url = n.get("url") or ""
            n_date = n.get("date") or ""
            n_body = n.get("content") or ""
            context_blocks.append(f"--- Official Notice ({n_date}): {n_title} ({n_url}) ---\n{n_body}")
            if n_url and n_url not in seen_urls:
                seen_urls.add(n_url)
                sources.append({"title": n_title, "url": n_url})

        for chunk in retrieved_chunks:
            if chunk.get("similarity_score", 0.0) < 0.15:
                continue
            title = chunk.get("title") or chunk.get("section") or "GPREC Document"
            url = chunk.get("source_url") or chunk.get("document_url") or ""
            content = chunk.get("content", "").strip()

            if content:
                context_blocks.append(f"--- Document: {title} ({url}) ---\n{content}")

            if url and url not in seen_urls:
                seen_urls.add(url)
                sources.append({"title": title, "url": url})

        context_text = "\n\n".join(context_blocks[:6])
        system_prompt = self._build_system_prompt(study_mode=study_mode, subject=subject, context_text=context_text)

        # Build conversational messages array with recent history
        messages: List[Dict[str, str]] = [{"role": "system", "content": system_prompt}]
        if history:
            for turn in history[-10:]:
                role = (turn.get("role") or "").strip().lower()
                content = (turn.get("content") or "").strip()
                if role in ("user", "assistant") and content:
                    messages.append({"role": role, "content": content})
        messages.append({"role": "user", "content": query})

        answer_text, llm_name = self._call_llm(messages, temperature=0.55 if study_mode else 0.7)

        # Graceful offline fallback only if all LLM providers failed
        if not answer_text:
            if notes_matches:
                notes_bullet_list = "\n".join([
                    f"- **Unit {n['unit_number'] or 'All'} ({n['title']})**: [{n['filename']}](/api/academics/notes/download/{n['id']})"
                    for n in notes_matches
                ])
                answer_text = (
                    f"### 📚 Official Subject Notes for {notes_matches[0]['course_title']}\n\n"
                    f"{notes_bullet_list}\n\n"
                    "*Tap any link above or the source chips below to download.*"
                )
            elif notice_matches:
                top_n = notice_matches[0]
                answer_text = f"### 📢 {top_n['title']}\n\n{top_n['content']}"
            elif retrieved_chunks:
                answer_text = retrieved_chunks[0].get("content", "").strip()
            else:
                answer_text = (
                    "I'm currently unable to reach the cloud AI model right now (offline or rate-limited). "
                    "Please check your internet/API connection and try again in a moment — or browse **Academics**, **Notices**, and **Deadlines** directly!"
                )

        latency = round(time.perf_counter() - t0, 3)

        return {
            "query": query,
            "answer": answer_text,
            "sources": sources[:5],
            "confidence": 0.95 if (sources or answer_text) else 0.50,
            "processing_time": latency,
            "study_mode": study_mode,
            "llm_used": llm_name
        }
