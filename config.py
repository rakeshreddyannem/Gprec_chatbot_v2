import gzip
import os
import shutil
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv(override=False)

# Enable offline mode for cached HuggingFace models (instant local loading, zero network delay)
os.environ.setdefault("HF_HUB_OFFLINE", "1")
os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

def _ensure_decompressed(target_path: Path):
    """Auto-extract .gz archives on cloud/Docker boot if uncompressed file is absent."""
    gz_path = Path(str(target_path) + ".gz")
    if (not target_path.exists() or target_path.stat().st_size == 0) and gz_path.exists():
        print(f"[CONFIG] Extracting {gz_path.name} -> {target_path.name}...")
        target_path.parent.mkdir(parents=True, exist_ok=True)
        with gzip.open(gz_path, "rb") as f_in, open(target_path, "wb") as f_out:
            shutil.copyfileobj(f_in, f_out)

# Directory roots where subject notes PDFs may be stored
NOTES_DIRS = [
    BASE_DIR.parent,
    BASE_DIR,
    DATA_DIR,
    BASE_DIR.parent.parent / "Ai_Chatbot",
    BASE_DIR.parent / "Ai_Chatbot",
    Path("D:/Final_Year-project/Ai_Chatbot")
]

DB_PATH = DATA_DIR / "gprec_knowledge.db"
VECTORSTORE_DIR = DATA_DIR / "vectorstore"
FAISS_INDEX_PATH = VECTORSTORE_DIR / "faiss_index.bin"
FAISS_METADATA_PATH = VECTORSTORE_DIR / "metadata.pkl"
RAG_FTS_PATH = VECTORSTORE_DIR / "rag_fts.db"

# Retrieval parameters
TOP_K = 10
HYBRID_SEMANTIC_WEIGHT = 0.7
HYBRID_BM25_WEIGHT = 0.3
EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"
LIGHTWEIGHT_RAG = os.getenv("LIGHTWEIGHT_RAG", "0") == "1"

_ensure_decompressed(DB_PATH)
_ensure_decompressed(RAG_FTS_PATH)
if not LIGHTWEIGHT_RAG or not RAG_FTS_PATH.exists():
    _ensure_decompressed(FAISS_METADATA_PATH)

# LLM parameters
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openrouter/free")

LLM_PROVIDER = os.getenv(
    "LLM_PROVIDER",
    "openrouter" if (OPENROUTER_API_KEY and not GEMINI_API_KEY) else "gemini",
)
