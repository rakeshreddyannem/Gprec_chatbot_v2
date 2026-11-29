import os
import gzip
import shutil
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv(override=False)

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

# Auto-decompress gprec_knowledge.db.gz if uncompressed db does not exist
DB_PATH = DATA_DIR / "gprec_knowledge.db"
compressed_db = DATA_DIR / "gprec_knowledge.db.gz"
if not DB_PATH.exists() and compressed_db.exists():
    print("[STARTUP] Auto-extracting gprec_knowledge.db.gz...")
    with gzip.open(compressed_db, "rb") as f_in, open(DB_PATH, "wb") as f_out:
        shutil.copyfileobj(f_in, f_out)
    print("[STARTUP] gprec_knowledge.db ready.")

# Auto-decompress metadata.pkl.gz if uncompressed metadata does not exist
VECTORSTORE_DIR = DATA_DIR / "vectorstore"
FAISS_INDEX_PATH = VECTORSTORE_DIR / "faiss_index.bin"
FAISS_METADATA_PATH = VECTORSTORE_DIR / "metadata.pkl"
compressed_meta = VECTORSTORE_DIR / "metadata.pkl.gz"
if not FAISS_METADATA_PATH.exists() and compressed_meta.exists():
    print("[STARTUP] Auto-extracting metadata.pkl.gz...")
    with gzip.open(compressed_meta, "rb") as f_in, open(FAISS_METADATA_PATH, "wb") as f_out:
        shutil.copyfileobj(f_in, f_out)
    print("[STARTUP] metadata.pkl ready.")

# Directory roots where subject notes PDFs are stored
NOTES_DIRS = [
    DATA_DIR,
    DATA_DIR / "Subject_notes_pdfs_semester_Wise",
    BASE_DIR / "data" / "Subject_notes_pdfs_semester_Wise",
]

# Retrieval parameters
TOP_K = 10
HYBRID_SEMANTIC_WEIGHT = 0.7
HYBRID_BM25_WEIGHT = 0.3
EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"

# LLM parameters (default: OpenRouter)
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "openrouter")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openrouter/free")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
