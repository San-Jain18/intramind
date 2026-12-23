from langchain_community.vectorstores import FAISS

import config
from embeddings import get_embeddings


def create_db(chunks):
    """Embed every chunk and save the FAISS index to disk."""
    db = FAISS.from_documents(chunks, get_embeddings())
    db.save_local(str(config.INDEX_DIR))