import sys

from retrieval.retriever import retrieve_with_scores

query = " ".join(sys.argv[1:]) or "What is the password policy?"

print("Query:", query)
for doc, score in retrieve_with_scores(query):
    print(f"{score:.3f}  {doc.metadata['file']}, page {doc.metadata['page']}")
    print(doc.page_content)
    print("-" * 60)