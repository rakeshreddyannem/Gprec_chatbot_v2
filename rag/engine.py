import os
import time
import pickle
import numpy as np
import requests
from typing import List, Dict, Any, Optional

# Import config first so offline HuggingFace environment flags apply before model imports
import config
from database.manager import DatabaseManager
from database.college_knowledge import lookup_institutional_knowledge

try:
    import faiss
    from sentence_transformers import SentenceTransformer
    EMBEDDINGS_AVAILABLE = True
except ImportError:
    faiss = None
    SentenceTransformer = None
    EMBEDDINGS_AVAILABLE = False

from rank_bm25 import BM25Okapi

try:
    from google import genai
    from google.genai import types
except ImportError:
    genai = None

class RAGEngine:
    def __init__(self):
        self.embedder = None
        self.dimension = 384
        if EMBEDDINGS_AVAILABLE and SentenceTransformer:
            try:
                print(f"[RAG] Loading embedding model: {config.EMBEDDING_MODEL_NAME}...")
                self.embedder = SentenceTransformer(config.EMBEDDING_MODEL_NAME)
                self.dimension = getattr(self.embedder, 'get_embedding_dimension', self.embedder.get_sentence_embedding_dimension)()
            except Exception as e:
                print(f"[RAG] Warning loading embedding model: {e}")
        else:
            print("[RAG] Running in High-Speed Ultra-Lightweight mode (BM25 + Institutional Knowledge Base).")

        # Load FAISS Index & Metadata
        self.index_path = config.FAISS_INDEX_PATH
        self.meta_path = config.FAISS_METADATA_PATH
        self.index = None
        self.metadata = []
        self.bm25 = None
        self._load_vectorstore()

        # Database manager for direct academic and subject notes retrieval
        self.db = DatabaseManager()

        # Configure Google Gemini Client
        self.gemini_client = None
        if config.GEMINI_API_KEY and genai:
            try:
                self.gemini_client = genai.Client(api_key=config.GEMINI_API_KEY)
            except Exception as e:
                print(f"[RAG] Warning initializing Gemini client: {e}")

    def _load_vectorstore(self):
        if self.meta_path.exists():
            print(f"[RAG] Loading metadata from {self.meta_path}...")
            with open(self.meta_path, 'rb') as f:
                self.metadata = pickle.load(f)

            # Build BM25 index over chunk contents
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

    def retrieve(self, query: str, top_k: int = config.TOP_K) -> List[Dict[str, Any]]:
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

    def answer(self, query: str, study_mode: bool = False, subject: Optional[str] = None) -> Dict[str, Any]:
        t0 = time.perf_counter()

        # 1. Authoritative Institutional & Procedural Knowledge Check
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

        retrieved_chunks = self.retrieve(query, top_k=config.TOP_K)

        # Build Context
        context_blocks = []
        sources = []
        seen_urls = set()

        # Check for matching official subject notes PDFs in knowledge base
        search_term = f"{subject} {query}" if subject else query
        notes_matches = self.db.search_subject_notes(search_term, limit=5)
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
                        "title": f"PDF: {note['course_title']} - Unit {note['unit_number']} ({note['filename']})",
                        "url": dl_url
                    })
            context_blocks.append("\n".join(notes_lines))

        for chunk in retrieved_chunks:
            title = chunk.get("title") or chunk.get("section") or "GPREC Document"
            url = chunk.get("source_url") or chunk.get("document_url") or ""
            content = chunk.get("content", "").strip()

            if content:
                context_blocks.append(f"--- Document: {title} ({url}) ---\n{content}")
            
            if url and url not in seen_urls:
                seen_urls.add(url)
                sources.append({"title": title, "url": url})

        context_text = "\n\n".join(context_blocks[:6])

        # Prompt Formulation
        mode_instruction = (
            "You are also serving in Study Mode: provide in-depth, structured academic explanations, "
            "unit-wise concepts, and illustrative examples based on GPREC R20/R23 syllabus."
            if study_mode else
            "Answer clearly and concisely strictly based on the provided official college context."
        )

        prompt = f"""You are the official GPREC AI Student Assistant for G. Pulla Reddy Engineering College (Autonomous), Kurnool.
{mode_instruction}

STRICT ANTI-HALLUCINATION RULES:
1. Base your answer strictly on the verified college documents below.
2. If the context does not contain the answer, politely state that official college records do not specify this information and advise visiting the respective departmental office.
3. Always cite official source titles or URLs when applicable.

OFFICIAL COLLEGE CONTEXT:
{context_text}

STUDENT QUERY:
{query}

OFFICIAL GROUNDED RESPONSE:"""

        # Generate response using LLM
        answer_text = ""
        llm_name = config.LLM_PROVIDER

        # Fallback excerpt from top retrieved college documents
        fallback_excerpt = (retrieved_chunks[0].get("content") if retrieved_chunks else "Official college records do not specify this information. Please visit the respective department office.")
        if notes_matches:
            notes_bullet_list = "\n".join([
                f"- **Unit {n['unit_number']} ({n['title']})**: [{n['filename']}](/api/academics/notes/download/{n['id']})"
                for n in notes_matches
            ])
            fallback_excerpt = f"### 📚 Official Subject Notes PDFs for {notes_matches[0]['course_title']}:\n\n{notes_bullet_list}\n\n*Click the unit links above or view the source chips below to download.*"
        else:
            fallback_excerpt = (retrieved_chunks[0].get("content") if retrieved_chunks else "Official college records do not specify this information. Please visit the respective department office.")

        if config.LLM_PROVIDER == "gemini" and self.gemini_client:
            try:
                response = self.gemini_client.models.generate_content(model=config.GEMINI_MODEL, contents=prompt)
                answer_text = response.text.strip()
            except Exception as e:
                print(f"[RAG] Gemini error: {e}. Falling back to top document.")
                answer_text = f"{fallback_excerpt}"
        elif config.OPENROUTER_API_KEY:
            try:
                headers = {
                    "Authorization": f"Bearer {config.OPENROUTER_API_KEY}",
                    "Content-Type": "application/json"
                }
                payload = {
                    "model": config.OPENROUTER_MODEL,
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.2
                }
                r = requests.post("https://openrouter.ai/api/v1/chat/completions", headers=headers, json=payload, timeout=15)
                if r.status_code == 200:
                    answer_text = r.json()["choices"][0]["message"]["content"].strip()
                else:
                    print(f"[RAG] OpenRouter HTTP {r.status_code}. Falling back to top document.")
                    answer_text = f"{fallback_excerpt}"
            except Exception as e:
                print(f"[RAG] OpenRouter connection error: {e}. Falling back to top document.")
                answer_text = f"{fallback_excerpt}"
        else:
            answer_text = fallback_excerpt

        latency = round(time.perf_counter() - t0, 3)

        return {
            "query": query,
            "answer": answer_text,
            "sources": sources[:5],
            "confidence": 0.95 if retrieved_chunks else 0.40,
            "processing_time": latency,
            "study_mode": study_mode,
            "llm_used": llm_name
        }
