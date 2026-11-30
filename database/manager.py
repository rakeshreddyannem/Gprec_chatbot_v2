import re
import sqlite3
import json
import urllib.parse
from pathlib import Path
from typing import List, Dict, Any, Optional
import config

class DatabaseManager:
    def __init__(self, db_path: Optional[Path] = None):
        self.db_path = db_path or config.DB_PATH

    def get_connection(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.db_path), timeout=30.0)
        conn.row_factory = sqlite3.Row
        # Enable WAL mode for high concurrency
        try:
            conn.execute("PRAGMA journal_mode = WAL;")
            conn.execute("PRAGMA busy_timeout = 30000;")
            conn.execute("PRAGMA synchronous = NORMAL;")
        except Exception:
            pass
        return conn

    def get_notices(
        self,
        limit: int = 50,
        offset: int = 0,
        category: Optional[str] = None,
        search: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        conn = self.get_connection()
        try:
            query = "SELECT * FROM notices WHERE is_active = 1"
            params: List[Any] = []

            if category and category.lower() != "all":
                query += " AND LOWER(category) = LOWER(?)"
                params.append(category)

            if search and search.strip():
                query += " AND (title LIKE ? OR raw_text LIKE ? OR department LIKE ?)"
                kw = f"%{search.strip()}%"
                params.extend([kw, kw, kw])

            query += " ORDER BY published_date DESC, notice_id DESC LIMIT ? OFFSET ?"
            params.extend([limit, offset])

            cursor = conn.cursor()
            cursor.execute(query, params)
            rows = cursor.fetchall()
            
            results = []
            for r in rows:
                item = dict(r)
                # Parse attachments safely
                att = item.get("attachment_urls") or ""
                parsed_urls = []
                if att.startswith("[") and att.endswith("]"):
                    try:
                        parsed_urls = json.loads(att)
                    except Exception:
                        parsed_urls = [u.strip() for u in att.split(",") if u.strip()]
                elif att:
                    parsed_urls = [u.strip() for u in att.split(",") if u.strip()]
                item["attachment_list"] = parsed_urls
                results.append(item)
            return results
        finally:
            conn.close()

    def get_deadlines(self) -> List[Dict[str, Any]]:
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT * FROM deadlines WHERE deadline_date IS NOT NULL AND TRIM(deadline_date) != '' "
                "ORDER BY deadline_date ASC"
            )
            return [dict(r) for r in cursor.fetchall()]
        finally:
            conn.close()

    def get_subjects(self, branch: Optional[str] = None, semester: Optional[int] = None) -> List[Dict[str, Any]]:
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            b_norm = branch.strip().upper() if branch else None

            # 1. Fetch from timetable_subjects (has faculty info)
            tt_query = "SELECT course_code, subject_name, branch, semester, faculty FROM timetable_subjects WHERE 1=1"
            tt_params = []
            if b_norm and b_norm != "ALL":
                tt_query += " AND UPPER(branch) = ?"
                tt_params.append(b_norm)
            if semester is not None:
                tt_query += " AND semester = ?"
                tt_params.append(semester)
            cursor.execute(tt_query, tt_params)
            tt_rows = [dict(r) for r in cursor.fetchall()]

            # 2. Fetch from syllabus table (all branches, all semesters, has official document_url)
            syl_query = """
                SELECT DISTINCT course_code, course_title, branch, semester, regulation, category, document_url
                FROM syllabus
                WHERE 1=1
            """
            syl_params = []
            if b_norm and b_norm != "ALL":
                if semester in (1, 2) and b_norm != "COMMON":
                    syl_query += " AND (UPPER(branch) = ? OR UPPER(branch) = 'COMMON')"
                    syl_params.append(b_norm)
                else:
                    syl_query += " AND UPPER(branch) = ?"
                    syl_params.append(b_norm)
            if semester is not None:
                syl_query += " AND semester = ?"
                syl_params.append(semester)

            cursor.execute(syl_query, syl_params)
            syl_rows = [dict(r) for r in cursor.fetchall()]

            # 3. Fetch from subject_notes counts
            notes_query = "SELECT course_title, count(*) as count FROM subject_notes GROUP BY course_title"
            cursor.execute(notes_query)
            notes_counts = {r["course_title"].upper(): r["count"] for r in cursor.fetchall()}

            # Build unified subject map
            unified: Dict[str, Dict[str, Any]] = {}

            # First add timetable rows
            for r in tt_rows:
                code = (r.get("course_code") or "").strip().upper()
                name = (r.get("subject_name") or "").strip()
                clean_name = re.sub(r'\(.*?\)', '', name).strip().upper()
                key = code if code else clean_name

                unified[key] = {
                    "course_code": r.get("course_code") or "",
                    "subject_name": name,
                    "branch": r.get("branch") or (b_norm or "COMMON"),
                    "semester": r.get("semester") or semester,
                    "faculty": r.get("faculty") or "GPREC Department Faculty",
                    "regulation": "R23",
                    "syllabus_url": "",
                    "notes_count": 0,
                    "has_notes": False,
                    "has_syllabus": False,
                }

            # Then merge/add syllabus rows
            for s in syl_rows:
                code = (s.get("course_code") or "").strip().upper()
                name = (s.get("course_title") or "").strip()
                if not name or len(name) < 3 or name.lower().startswith("elective") or name.lower().startswith("open elective"):
                    continue
                clean_name = re.sub(r'\(.*?\)', '', name).strip().upper()
                key = code if code else clean_name

                reg = s.get("regulation") or "R23"
                if reg.isdigit() and len(reg) == 4:
                    reg = f"R{reg[2:]}"

                doc_url = s.get("document_url") or ""

                if key in unified:
                    if doc_url:
                        unified[key]["syllabus_url"] = doc_url
                        unified[key]["has_syllabus"] = True
                    if reg:
                        unified[key]["regulation"] = reg
                else:
                    unified[key] = {
                        "course_code": s.get("course_code") or "",
                        "subject_name": name,
                        "branch": s.get("branch") or (b_norm or "COMMON"),
                        "semester": s.get("semester") or semester,
                        "faculty": "GPREC Department Faculty",
                        "regulation": reg,
                        "syllabus_url": doc_url,
                        "notes_count": 0,
                        "has_notes": False,
                        "has_syllabus": bool(doc_url),
                    }

            # Enrich with subject_notes count with accurate course alignment
            for key, subj in unified.items():
                s_name = subj["subject_name"].upper()
                clean_s = re.sub(r'\(.*?\)', '', s_name).strip()
                is_lab = "(P)" in s_name or "LAB" in s_name
                matched_count = 0
                tokens_s = set(w for w in re.sub(r'[^A-Z0-9]', ' ', clean_s).split() if len(w) > 2)

                for n_title, cnt in notes_counts.items():
                    n_is_lab = "(P)" in n_title or "LAB" in n_title
                    # Do not cross theory notes with labs
                    if is_lab != n_is_lab:
                        continue
                    clean_n = re.sub(r'\(.*?\)', '', n_title).strip()
                    tokens_n = set(w for w in re.sub(r'[^A-Z0-9]', ' ', clean_n).split() if len(w) > 2)
                    if tokens_s and tokens_n:
                        if tokens_s == tokens_n or (len(tokens_s.intersection(tokens_n)) >= min(len(tokens_s), len(tokens_n)) - 1 and len(tokens_s.intersection(tokens_n)) >= 2):
                            matched_count += cnt
                        elif subj["course_code"] and subj["course_code"] in n_title:
                            matched_count += cnt
                subj["notes_count"] = matched_count
                subj["has_notes"] = matched_count > 0

            # Include any remaining subjects from subject_notes without duplicating
            sn_query = "SELECT DISTINCT course_title, branch, semester FROM subject_notes WHERE 1=1"
            sn_params = []
            if b_norm and b_norm != "ALL":
                sn_query += " AND UPPER(branch) = ?"
                sn_params.append(b_norm)
            if semester is not None:
                sn_query += " AND semester = ?"
                sn_params.append(semester)
            cursor.execute(sn_query, sn_params)
            for sn_row in cursor.fetchall():
                sn = dict(sn_row)
                sn_title = sn["course_title"].strip()
                clean_sn = re.sub(r'\(.*?\)', '', sn_title).strip().upper()
                tokens_sn = set(w for w in re.sub(r'[^A-Z0-9]', ' ', clean_sn).split() if len(w) > 2)

                # Check if already present in unified values
                already_exists = False
                for item in unified.values():
                    clean_item = re.sub(r'\(.*?\)', '', item["subject_name"]).strip().upper()
                    tokens_item = set(w for w in re.sub(r'[^A-Z0-9]', ' ', clean_item).split() if len(w) > 2)
                    if tokens_sn and tokens_item:
                        overlap = len(tokens_sn.intersection(tokens_item))
                        if overlap >= 2 or overlap == min(len(tokens_sn), len(tokens_item)):
                            already_exists = True
                            break

                if not already_exists:
                    cnt = notes_counts.get(sn_title.upper(), 0)
                    unified[clean_sn] = {
                        "course_code": "",
                        "subject_name": sn_title,
                        "branch": sn.get("branch") or (b_norm or "COMMON"),
                        "semester": sn.get("semester") or semester,
                        "faculty": "GPREC Department Faculty",
                        "regulation": "R20/R23",
                        "syllabus_url": f"/api/academics/syllabus/download?course_title={urllib.parse.quote(sn_title)}",
                        "notes_count": cnt,
                        "has_notes": True,
                        "has_syllabus": True,
                    }

            result_list = list(unified.values())
            result_list.sort(key=lambda x: (x.get("course_code") or "ZZZ", x.get("subject_name", "")))
            return result_list
        finally:
            conn.close()

    def get_units_for_subject(self, course_title: str) -> List[Dict[str, Any]]:
        conn = self.get_connection()
        try:
            cursor = conn.cursor()

            acronym_match = re.findall(r'\(([A-Za-z0-9]+)\)', course_title)
            acronym = acronym_match[0] if acronym_match else ""

            clean_title = course_title.split('(')[0].strip()
            words = [w for w in re.sub(r'[^a-zA-Z0-9]', ' ', clean_title).split() if len(w) > 2 and w.lower() not in ('and', 'the', 'for', 'with', 'part')]
            pattern = "%" + "%".join(words) + "%" if words else f"%{clean_title}%"

            # 1. Search syllabus table
            cursor.execute(
                """
                SELECT id, course_code, course_title, regulation, branch, semester,
                       unit_number, unit_title, topics, textbooks, outcomes, document_url
                FROM syllabus
                WHERE course_title LIKE ?
                   OR (length(?) > 1 AND (course_title LIKE ? OR course_code LIKE ?))
                   OR course_title LIKE ?
                ORDER BY unit_number ASC
                """,
                (pattern, acronym, f"%({acronym})%", f"%{acronym}%", f"%{clean_title}%")
            )
            syllabus_rows = [dict(r) for r in cursor.fetchall()]

            # Query subject_notes for any uploaded faculty notes
            cursor.execute(
                """
                SELECT id, title, filename, unit_number, file_size
                FROM subject_notes
                WHERE course_title LIKE ? OR (length(?) > 1 AND course_title LIKE ?)
                ORDER BY unit_number ASC, id ASC
                """,
                (f"%{clean_title}%", acronym, f"%{acronym}%")
            )
            note_rows = [dict(r) for r in cursor.fetchall()]

            # Deduplicate syllabus units by unit_number
            if syllabus_rows:
                seen_units = set()
                unique_units = []
                for row in syllabus_rows:
                    u_num = row.get("unit_number")
                    if u_num not in seen_units:
                        seen_units.add(u_num)
                        # Attach notes matching this unit or course-level notes
                        matching_notes = [
                            {
                                "id": n["id"],
                                "title": n["title"],
                                "filename": n["filename"],
                                "file_size": n["file_size"],
                                "download_url": f"/api/academics/notes/download/{n['id']}"
                            }
                            for n in note_rows
                            if n.get("unit_number") == u_num or n.get("unit_number") is None
                        ]
                        row["notes"] = matching_notes
                        safe_title = urllib.parse.quote(course_title)
                        if matching_notes:
                            row["download_url"] = matching_notes[0]["download_url"]
                            row["has_notes"] = True
                        else:
                            # Dynamic PDF generator route for subjects without uploaded faculty notes
                            row["download_url"] = f"/api/academics/notes/generate-pdf?course_title={safe_title}&unit_number={u_num}"
                            row["has_notes"] = True
                        # Always route syllabus PDF through the backend download endpoint to guarantee delivery without 404s
                        row["syllabus_pdf_url"] = f"/api/academics/syllabus/download?course_title={safe_title}"
                        unique_units.append(row)
                return sorted(unique_units, key=lambda x: (x.get("unit_number") or 0))

            # 2. Fallback to subject_notes
            cursor.execute(
                "SELECT * FROM subject_notes WHERE course_title LIKE ? ORDER BY unit_number ASC",
                (f"%{clean_title}%",)
            )
            raw_notes = [dict(r) for r in cursor.fetchall()]
            fallback_units = []
            for n in raw_notes:
                u_num = n.get("unit_number") or 1
                fallback_units.append({
                    "unit_number": u_num,
                    "unit_title": n.get("title", f"Unit {u_num}"),
                    "topics": n.get("description") or f"Topics covered in {n.get('title')}",
                    "textbooks": "",
                    "document_url": f"/api/academics/syllabus/download?course_title={urllib.parse.quote(clean_title)}",
                    "syllabus_pdf_url": f"/api/academics/syllabus/download?course_title={urllib.parse.quote(clean_title)}",
                    "download_url": f"/api/academics/notes/download/{n['id']}",
                    "has_notes": True,
                    "notes": [{
                        "id": n["id"],
                        "title": n["title"],
                        "filename": n["filename"],
                        "file_size": n["file_size"],
                        "download_url": f"/api/academics/notes/download/{n['id']}"
                    }]
                })
            return fallback_units
        finally:
            conn.close()

    def get_all_notes(
        self,
        branch: Optional[str] = None,
        semester: Optional[int] = None,
        subject: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            query = """
                SELECT id, branch, semester, course_title, unit_number, title, filename, file_size, file_type, category, created_at
                FROM subject_notes
                WHERE 1=1
            """
            params = []
            if branch and branch.upper() != "ALL":
                query += " AND UPPER(branch) = ?"
                params.append(branch.upper())
            if semester is not None:
                query += " AND semester = ?"
                params.append(semester)
            if subject and subject.strip():
                clean_subj = subject.split('(')[0].strip()
                query += " AND course_title LIKE ?"
                params.append(f"%{clean_subj}%")
            query += " ORDER BY branch, semester, course_title, unit_number ASC, id ASC"
            cursor.execute(query, params)
            notes = []
            for r in cursor.fetchall():
                item = dict(r)
                item["download_url"] = f"/api/academics/notes/download/{item['id']}"
                notes.append(item)
            return notes
        finally:
            conn.close()

    def get_note_by_id(self, note_id: int) -> Optional[Dict[str, Any]]:
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM subject_notes WHERE id = ?", (note_id,))
            row = cursor.fetchone()
            return dict(row) if row else None
        finally:
            conn.close()

    def search_subject_notes(self, query: str, subject: Optional[str] = None, limit: int = 5) -> List[Dict[str, Any]]:
        """
        Searches official subject notes in GPREC database with high precision.
        Only returns notes if:
        1. An explicit subject is provided, OR
        2. The query explicitly mentions a known course name or course acronym.
        """
        conn = self.get_connection()
        try:
            cursor = conn.cursor()

            # If an explicit subject is chosen, search directly for that course
            if subject and subject.strip():
                clean_subj = subject.split('(')[0].strip()
                cursor.execute(
                    "SELECT * FROM subject_notes WHERE course_title LIKE ? ORDER BY unit_number ASC LIMIT ?",
                    (f"%{clean_subj}%", limit)
                )
                notes = [dict(r) for r in cursor.fetchall()]
                if notes:
                    return notes

            # Known official courses with downloadable notes
            course_map = {
                'emf': 'ELECTROMAGNETIC FIELD THEORY',
                'electromagnetic': 'ELECTROMAGNETIC FIELD THEORY',
                'uhv': 'UNIVERSAL HUMAN VALUES',
                'human values': 'UNIVERSAL HUMAN VALUES',
                'analog circuits': 'ANALOG CIRCUITS',
                'control systems': 'CONTROL SYSTEMS ENGINEERING',
                'induction and synchronous': 'INDUCTION AND SYNCHRONOUS MACHINES',
                'synchronous machines': 'INDUCTION AND SYNCHRONOUS MACHINES',
                'ism': 'INDUCTION AND SYNCHRONOUS MACHINES',
                'python': 'INTRODUCTION TO PYTHON PROGRAMMING',
                'ipp': 'INTRODUCTION TO PYTHON PROGRAMMING',
                'quantum mechanics': 'INTRODUCTION TO QUANTUM MECHANICS',
                'iqm': 'INTRODUCTION TO QUANTUM MECHANICS',
                'power systems': 'POWER SYSTEMS',
                'power system': 'POWER SYSTEMS',
                'ps-ii': 'POWER SYSTEMS',
                'electrical measurements': 'ELECTRICAL MEASUREMENTS AND INSTRUMENTATION',
                'emi': 'ELECTRICAL MEASUREMENTS AND INSTRUMENTATION',
                'switchgear': 'SWITCHGEAR AND PROTECTION',
                'sgp': 'SWITCHGEAR AND PROTECTION',
                'digital signal processing': 'ELEMENTS OF DIGITAL SIGNAL PROCESSING',
                'dsp': 'ELEMENTS OF DIGITAL SIGNAL PROCESSING',
                'edsp': 'ELEMENTS OF DIGITAL SIGNAL PROCESSING',
                'management science': 'MANAGEMENT SCIENCE',
                'psoc': 'POWER SYSTEM OPERATION AND CONTROL',
                'uee': 'UTILIZATION OF ELECTRICAL ENERGY',
            }

            q_lower = query.lower()
            matched_course = None
            for key, cname in course_map.items():
                pattern = r'\b' + re.escape(key) + r'\b'
                if re.search(pattern, q_lower):
                    matched_course = cname
                    break

            if not matched_course:
                # Do not return random notes if no course was referenced in the query
                return []

            # Check if a specific unit is asked
            unit_match = re.search(r'unit\s*([1-5])', q_lower)
            if unit_match:
                u_num = int(unit_match.group(1))
                cursor.execute(
                    "SELECT * FROM subject_notes WHERE course_title LIKE ? AND unit_number = ? LIMIT 1",
                    (f"%{matched_course}%", u_num)
                )
                unit_notes = [dict(r) for r in cursor.fetchall()]
                if unit_notes:
                    return unit_notes

            cursor.execute(
                "SELECT * FROM subject_notes WHERE course_title LIKE ? ORDER BY unit_number ASC LIMIT ?",
                (f"%{matched_course}%", limit)
            )
            return [dict(r) for r in cursor.fetchall()]
        finally:
            conn.close()

    def search_relevant_notices(self, query: str, limit: int = 4) -> List[Dict[str, Any]]:
        """
        Directly searches active college notices, circulars, exam timetables, and fee deadlines
        when the user asks administrative / circular questions.
        Returns high-confidence matched notices with clean titles and document URLs.
        """
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            q_lower = query.lower()

            # Signals that indicate the student is asking about notices/circulars/deadlines/exams
            notice_signals = [
                'fee', 'fees', 'exam', 'examination', 'timetable', 'time table', 'schedule',
                'sessional', 'holiday', 'holidays', 'admission', 'admissions', 'placement',
                'result', 'results', 'registration', 'deadline', 'condonation', 'circular',
                'notice', 'notices', 'hall ticket', 'attendance', 'm.tech', 'b.tech', 'semester',
                'sem', 'payment', 'last date', 'due date', 'notification', 'revaluation'
            ]

            if not any(sig in q_lower for sig in notice_signals):
                return []

            # Tokenize query for keyword matching
            stop_words = {
                'what', 'when', 'where', 'who', 'how', 'is', 'the', 'for', 'in', 'of', 'and', 'to',
                'a', 'an', 'are', 'can', 'you', 'please', 'tell', 'me', 'about', 'gprec', 'college'
            }
            tokens = [w for w in re.split(r'[^a-zA-Z0-9]+', q_lower) if len(w) >= 3 and w not in stop_words]
            if not tokens:
                return []

            # Build search clause
            clauses = []
            params = []
            for t in tokens:
                clauses.append("(LOWER(title) LIKE ? OR LOWER(raw_text) LIKE ? OR LOWER(document_url) LIKE ?)")
                kw = f"%{t}%"
                params.extend([kw, kw, kw])

            # Query database
            sql = f"""
                SELECT notice_id, title, published_date, department, category, source_url, document_url, raw_text
                FROM notices
                WHERE is_active = 1 AND ({' OR '.join(clauses)})
                ORDER BY published_date DESC, notice_id DESC
                LIMIT 25
            """
            cursor.execute(sql, params)
            rows = cursor.fetchall()
            if not rows:
                return []

            scored_notices = []
            for r in rows:
                item = dict(r)
                doc_url = item.get("document_url") or item.get("source_url") or ""
                title = item.get("title") or ""
                raw = item.get("raw_text") or ""

                # Compute keyword match count
                haystack = f"{title} {raw} {doc_url}".lower()
                matches = sum(1 for t in tokens if t in haystack)
                if matches == 0:
                    continue

                # Clean Title Generator
                clean_title = title.strip()
                if clean_title.lower() in ("circular", "notice", "gprec document", "") or "g.pulla reddy" in clean_title.lower():
                    # Extract from URL filename if available
                    if doc_url:
                        fname = doc_url.split('/')[-1]
                        fname_clean = re.sub(r'\.pdf|\.html?$', '', fname, flags=re.I).replace('-', ' ').replace('_', ' ').strip()
                        if len(fname_clean) >= 4 and not fname_clean.isdigit():
                            clean_title = fname_clean.title()
                    # Fallback to first line of text
                    if clean_title.lower() in ("circular", "notice", "") and raw:
                        first_line = raw.strip().split('\n')[0][:70].strip()
                        if len(first_line) >= 5:
                            clean_title = first_line

                scored_notices.append({
                    "notice_id": item["notice_id"],
                    "title": clean_title,
                    "url": doc_url,
                    "date": item.get("published_date") or "",
                    "category": item.get("category") or "General",
                    "content": raw[:400] if raw else "",
                    "score": matches
                })

            scored_notices.sort(key=lambda x: (x["score"], x["date"]), reverse=True)
            return scored_notices[:limit]
        finally:
            conn.close()

    def get_stats(self) -> Dict[str, Any]:
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM notices WHERE is_active = 1")
            total_notices = cursor.fetchone()[0]
            cursor.execute("SELECT COUNT(*) FROM pages")
            total_pages = cursor.fetchone()[0]
            cursor.execute("SELECT COUNT(*) FROM deadlines")
            total_deadlines = cursor.fetchone()[0]
            return {
                "total_notices": total_notices,
                "total_pages": total_pages,
                "total_deadlines": total_deadlines,
                "status": "online"
            }
        finally:
            conn.close()
