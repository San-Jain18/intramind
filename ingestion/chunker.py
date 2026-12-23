from langchain_text_splitters import RecursiveCharacterTextSplitter

import config

splitter = RecursiveCharacterTextSplitter(
    chunk_size=config.CHUNK_SIZE,
    chunk_overlap=config.CHUNK_OVERLAP,
)


def chunk_docs(docs):
    return splitter.split_documents(docs)