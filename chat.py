from rag import answer_question

while True:
    query = input("\nAsk a question (or 'bye'): ").strip()
    if query.lower() == "bye":
        break
    if not query:
        continue

    result = answer_question(query)
    print("\n" + result["answer"])
    for source in result["sources"]:
        print(f"  - {source['file']}, page {source['page']}")