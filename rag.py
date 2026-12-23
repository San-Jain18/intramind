from llm.model import NOT_FOUND, generate
from retrieval.retriever import retrieve


def answer_question(query):
    docs = retrieve(query)
    if not docs:
        return {"answer": NOT_FOUND, "sources": []}

    context = "\n\n".join(doc.page_content for doc in docs)
    answer = generate(context, query)

    # Several chunks can come from the same page, so list each page once
    sources = []
    for doc in docs:
        source = {"file": doc.metadata["file"], "page": doc.metadata["page"]}
        if source not in sources:
            sources.append(source)

    return {"answer": answer, "sources": sources}