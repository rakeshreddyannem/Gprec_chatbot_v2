import json
import mimetypes
import re
from pathlib import Path
from typing import List, Optional, Dict
from fastapi import FastAPI, HTTPException, Query, Response, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

import config
from database.manager import DatabaseManager
from database.pdf_generator import generate_subject_notes_pdf

# Initialize FastAPI Application
app = FastAPI(
    title="GPREC AI Student Assistant API",
    description="Intelligent RAG Assistant for G. Pulla Reddy Engineering College (Autonomous), Kurnool",
    version="2.0.0"
)

# -----------------------------------------------------------------------------
# CORS & Private Network Access (PNA) Configuration
# -----------------------------------------------------------------------------
# Modern Chrome blocks public/localhost calls unless PNA headers are explicitly allowed.
@app.middleware("http")
async def add_private_network_access_header(request: Request, call_next):
    if request.method == "OPTIONS":
        response = Response()
        response.headers["Access-Control-Allow-Origin"] = "*"
        response.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"
        response.headers["Access-Control-Allow-Headers"] = "*"
        response.headers["Access-Control-Allow-Private-Network"] = "true"
        return response

    response = await call_next(request)
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Private-Network"] = "true"
    return response

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Database
db = DatabaseManager()
_rag = None

def get_rag():
    global _rag
    if _rag is None:
        from rag.engine import RAGEngine
        _rag = RAGEngine()
    return _rag

@app.on_event("startup")
def startup_event():
    try:
        from populate_curriculum import seed_database
        seed_database(config.DB_PATH)
    except Exception as e:
        print(f"Curriculum seed note: {e}")

    # Warm up RAG in a background thread so the server binds to the port in 0.1s
    import threading
    def warmup():
        try:
            get_rag()
            print("[STARTUP] RAG Engine warmed up successfully.")
        except Exception as e:
            print(f"[STARTUP] RAG warmup note: {e}")
    threading.Thread(target=warmup, daemon=True).start()

# -----------------------------------------------------------------------------
# Request & Response Schemas
# -----------------------------------------------------------------------------

class ChatRequest(BaseModel):
    message: str = Field(..., description="Student's query or doubt")
    session_id: Optional[str] = Field(None, description="Optional conversation session ID")
    study_mode: bool = Field(False, description="Whether to activate in-depth syllabus explanation")
    subject: Optional[str] = Field(None, description="Optional subject or course name for focused subject assistance")
    history: Optional[List[Dict[str, str]]] = Field(
        default=None,
        description="Optional recent conversation turns [{'role': 'user'|'assistant', 'content': '...'}]"
    )

class SourceItem(BaseModel):
    title: str
    url: str

class ChatResponse(BaseModel):
    query: str
    answer: str
    sources: List[SourceItem]
    confidence: float
    processing_time: float
    study_mode: bool
    llm_used: str
    mode_restriction: Optional[str] = None

class HealthResponse(BaseModel):
    status: str
    total_notices: int
    total_pages: int
    total_deadlines: int
    vector_dimension: int
    llm_provider: str

# -----------------------------------------------------------------------------
# API Endpoints
# -----------------------------------------------------------------------------

@app.get("/", tags=["General"])
def root():
    return {
        "app": "GPREC AI Student Assistant API",
        "version": "2.0.0",
        "status": "operational",
        "documentation": "/docs",
        "endpoints": [
            "/api/chat",
            "/api/notices",
            "/api/deadlines",
            "/api/academics/subjects",
            "/api/academics/syllabus",
            "/api/health"
        ]
    }

@app.get("/health", tags=["General"])
@app.get("/api/health", response_model=HealthResponse, tags=["General"])
def get_health():
    stats = db.get_stats()
    vec_dim = _rag.dimension if _rag is not None else 384
    return HealthResponse(
        status="online",
        total_notices=stats["total_notices"],
        total_pages=stats["total_pages"],
        total_deadlines=stats["total_deadlines"],
        vector_dimension=vec_dim,
        llm_provider=config.LLM_PROVIDER
    )

@app.post("/api/chat", response_model=ChatResponse, tags=["AI Assistant"])
@app.post("/api/v1/chat", response_model=ChatResponse, tags=["AI Assistant"])
def chat(request: ChatRequest):
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Query message cannot be empty.")
    
    rag_engine = get_rag()
    result = rag_engine.answer(
        request.message,
        study_mode=request.study_mode,
        subject=request.subject,
        history=request.history,
    )
    return ChatResponse(
        query=result["query"],
        answer=result["answer"],
        sources=[SourceItem(title=s["title"], url=s["url"]) for s in result["sources"]],
        confidence=result["confidence"],
        processing_time=result["processing_time"],
        study_mode=result["study_mode"],
        llm_used=result["llm_used"],
        mode_restriction=result.get("mode_restriction")
    )

@app.get("/api/notices", tags=["Circulars & Notices"])
def get_notices(
    category: Optional[str] = Query(None, description="Category filter (e.g. Examination, Admissions, General)"),
    search: Optional[str] = Query(None, description="Keyword search in circular titles and text"),
    limit: int = Query(30, ge=1, le=100),
    offset: int = Query(0, ge=0)
):
    notices = db.get_notices(limit=limit, offset=offset, category=category, search=search)
    return {
        "total": len(notices),
        "limit": limit,
        "offset": offset,
        "notices": notices
    }

@app.get("/api/deadlines", tags=["Circulars & Notices"])
def get_deadlines():
    deadlines = db.get_deadlines()
    return {
        "total": len(deadlines),
        "deadlines": deadlines
    }

from fastapi.responses import FileResponse, Response, RedirectResponse
try:
    from academic_pdf_generator import generate_subject_notes_pdf
except ImportError:
    generate_subject_notes_pdf = None

@app.get("/api/academics/subjects", tags=["Academics"])
def get_subjects(
    branch: Optional[str] = Query(None, description="Department branch filter (e.g. CSE, CSM, ECE, EEE, ME, CE, COMMON)"),
    semester: Optional[int] = Query(None, description="Semester (1 to 8)")
):
    subjects = db.get_subjects(branch=branch, semester=semester)
    return {
        "total": len(subjects),
        "branch": branch,
        "semester": semester,
        "subjects": subjects
    }

@app.get("/api/academics/syllabus", tags=["Academics"])
def get_syllabus(
    course_title: str = Query(..., description="Course/Subject title to retrieve syllabus units"),
    branch: Optional[str] = Query(None, description="Optional branch filter (e.g. EEE)"),
    semester: Optional[int] = Query(None, description="Optional semester filter")
):
    units = db.get_units_for_subject(course_title, branch=branch, semester=semester)
    if not units:
        raise HTTPException(status_code=404, detail=f"No syllabus found for subject '{course_title}'.")

    # Extract syllabus PDF URL and all matched notes if available
    syl_url = ""
    all_notes = []
    for u in units:
        if not syl_url and u.get("document_url"):
            syl_url = u["document_url"]
        if not all_notes and u.get("all_notes"):
            all_notes = u["all_notes"]

    return {
        "course_title": course_title,
        "units_count": len(units),
        "syllabus_pdf_url": syl_url,
        "full_notes_download_url": f"/api/academics/notes/generate-pdf?course_title={course_title}",
        "all_notes": all_notes,
        "units": units
    }

@app.get("/api/academics/notes", tags=["Academics"])
def get_notes(
    branch: Optional[str] = Query(None, description="Department branch filter (e.g. EEE, CSE, ECE)"),
    semester: Optional[int] = Query(None, description="Semester (1 to 8)"),
    subject: Optional[str] = Query(None, description="Course title filter")
):
    notes = db.get_all_notes(branch=branch, semester=semester, subject=subject)
    return {
        "total": len(notes),
        "branch": branch,
        "semester": semester,
        "notes": notes
    }

@app.api_route("/api/academics/notes/download/{note_id}", methods=["GET", "HEAD"], tags=["Academics"])
def download_note(note_id: int):
    note = db.get_note_by_id(note_id)
    if not note:
        raise HTTPException(status_code=404, detail="Subject note not found.")

    rel_path = note.get("filepath") or note.get("file_path", "")
    full_path = Path(rel_path)
    if not full_path.exists():
        # Search relative to known notes directories
        for base in config.NOTES_DIRS:
            candidate = base / rel_path
            if candidate.exists():
                full_path = candidate
                break

    if not full_path.exists():
        drive_id = (note.get("drive_file_id") or "").strip()
        if drive_id:
            return RedirectResponse(
                url=f"https://drive.google.com/uc?export=download&id={drive_id}",
                status_code=307,
            )
        raise HTTPException(status_code=404, detail="Note file not found on disk.")

    filename = note.get("filename") or full_path.name or f"GPREC_Note_{note_id}.pdf"
    suffix = full_path.suffix.lower()
    if suffix == ".pdf":
        media_type = "application/pdf"
    elif suffix == ".docx":
        media_type = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    elif suffix == ".doc":
        media_type = "application/msword"
    else:
        media_type = mimetypes.guess_type(str(full_path))[0] or "application/octet-stream"

    return FileResponse(
        path=str(full_path),
        filename=filename,
        media_type=media_type,
        headers={"Content-Disposition": f'attachment; filename="{filename}"'}
    )

@app.api_route("/api/academics/syllabus/download", methods=["GET", "HEAD"], tags=["Academics"])
def download_syllabus_pdf(
    course_title: Optional[str] = Query(None, description="Subject name to download syllabus for"),
    url: Optional[str] = Query(None, description="Direct syllabus document URL")
):
    target_url = url
    doc_branch = "ACADEMIC"
    doc_title = course_title or "Syllabus"

    if not target_url and course_title:
        units = db.get_units_for_subject(course_title)
        for u in units:
            if u.get("document_url"):
                target_url = u["document_url"]
                doc_branch = u.get("branch") or doc_branch
                break

    if not target_url and not course_title:
        raise HTTPException(status_code=404, detail="No official syllabus document found for this subject.")

    # Cache locally to prevent redundant downloads and provide offline resilience
    cache_dir = config.DATA_DIR / "syllabus_cache"
    cache_dir.mkdir(parents=True, exist_ok=True)
    clean_name = re.sub(r'[^a-zA-Z0-9_\-]', '_', doc_title).strip('_')
    cached_file = cache_dir / f"{clean_name}_Syllabus.pdf"

    if cached_file.exists() and cached_file.stat().st_size > 1000:
        return FileResponse(
            path=str(cached_file),
            filename=f"GPREC_{clean_name}_Syllabus.pdf",
            media_type="application/pdf",
            headers={"Content-Disposition": f'attachment; filename="GPREC_{clean_name}_Syllabus.pdf"'}
        )

    if isinstance(target_url, str) and target_url.startswith(("http://", "https://")):
        try:
            import requests
            resp = requests.get(target_url, timeout=20, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"})
            if resp.status_code == 200 and len(resp.content) > 1000:
                cached_file.write_bytes(resp.content)
                return FileResponse(
                    path=str(cached_file),
                    filename=f"GPREC_{clean_name}_Syllabus.pdf",
                    media_type="application/pdf",
                    headers={"Content-Disposition": f'attachment; filename="GPREC_{clean_name}_Syllabus.pdf"'}
                )
        except Exception:
            pass

    # Dynamically generate verified syllabus PDF when external link is unavailable
    units = db.get_units_for_subject(course_title or doc_title)
    first_unit = units[0] if units else {}
    pdf_bytes = generate_subject_notes_pdf(
        course_title=course_title or doc_title,
        course_code=first_unit.get("course_code", ""),
        branch=first_unit.get("branch", "Engineering"),
        semester=first_unit.get("semester"),
        regulation=first_unit.get("regulation", "R23"),
        units=units
    )
    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="GPREC_{clean_name}_Syllabus.pdf"'}
    )

@app.api_route("/api/academics/notes/generate-pdf", methods=["GET", "HEAD"], tags=["Academics"])
def generate_notes_pdf_endpoint(
    course_title: str = Query(..., description="Course name"),
    unit_number: Optional[int] = Query(None, description="Optional unit number to focus on")
):
    units = db.get_units_for_subject(course_title)
    if not units:
        raise HTTPException(status_code=404, detail=f"No syllabus found for subject '{course_title}'.")

    # If unit_number is specified, filter to that unit
    filtered_units = units
    if unit_number is not None:
        filtered_units = [u for u in units if u.get("unit_number") == unit_number]
        if not filtered_units:
            filtered_units = units

    first_unit = filtered_units[0] if filtered_units else {}
    course_code = first_unit.get("course_code") or ""
    branch = first_unit.get("branch") or "Engineering"
    semester = first_unit.get("semester") or None
    regulation = first_unit.get("regulation") or "R23"

    # Fetch any relevant formula knowledge from engine if present
    rag_inst = get_rag()
    formula_notes = getattr(rag_inst, "MATH_FORMULA_KNOWLEDGE", {}).get(course_title.lower(), "")

    clean_filename = re.sub(r'[^a-zA-Z0-9_\-]', '_', course_title).strip('_')
    if unit_number is not None:
        clean_filename += f"_Unit_{unit_number}"
    clean_filename += "_GPREC_Notes.pdf"

    if not generate_subject_notes_pdf:
        raise HTTPException(
            status_code=501,
            detail="Dynamic PDF generator requires 'reportlab'. Pre-compiled unit notes PDFs can be downloaded directly from /api/academics/notes/download/{id}."
        )

    pdf_bytes = generate_subject_notes_pdf(
        course_title=course_title,
        course_code=course_code,
        branch=branch,
        semester=semester,
        regulation=regulation,
        units=filtered_units,
        formula_notes=formula_notes
    )

    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="{clean_filename}"'}
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
