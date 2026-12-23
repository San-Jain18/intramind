"""All settings in one place."""
from pathlib import Path

ROOT = Path(__file__).parent

# Data
METADATA_CSV = ROOT / "data" / "master.csv"
FILES_DIR = ROOT / "data" / "files"

INDEX_DIR = ROOT / "vector_db" / "faiss_index"

# Chunking (sizes are in characters, not tokens)
CHUNK_SIZE = 800
CHUNK_OVERLAP = 100

EMBEDDING_MODEL = str(ROOT / "models" / "bge-small-en-v1.5")

# Retrieval
TOP_K = 5
MIN_SIMILARITY = 0.5  # starting guess, we'll tune it

# LLM
OLLAMA_URL = "http://localhost:11434/api/generate"
LLM_MODEL = "qwen2.5:3b"
LLM_TIMEOUT = 120  # seconds

# API address used by the Streamlit page
API_URL = "http://localhost:8000/chat"