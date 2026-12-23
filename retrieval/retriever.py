from functools import lru_cache

from langchain_community.vectorstores import FAISS

import config
from embeddings import get_embeddings


@lru_cache(maxsize=1)
def get_db():
    # Only load an index you built yourself: pickle files can run code
    return FAISS.load_local(
        str(config.INDEX_DIR),
        get_embeddings(),
        allow_dangerous_deserialization=True,
    )


def retrieve_with_scores(query):
    """Return the top-k (document, cosine similarity) pairs, best first."""
    results = get_db().similarity_search_with_score(query, k=config.TOP_K)
    # FAISS gives squared distance. For normalized vectors: cosine = 1 - d / 2
    return [(doc, 1 - float(distance) / 2) for doc, distance in results]


def retrieve(query):
    """Keep only the chunks that are similar enough."""
    return [doc for doc, score in retrieve_with_scores(query) if score >= config.MIN_SIMILARITY]