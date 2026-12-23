import pandas as pd

import config
from llm.model import NOT_FOUND
from rag import answer_question
from retrieval.retriever import retrieve_with_scores

EVAL_DIR = config.ROOT / "eval"
questions = pd.read_csv(EVAL_DIR / "questions.csv", dtype=str).fillna("")

hits_1 = hits_5 = answerable = refused = unanswerable = 0
rows = []

for q in questions.to_dict(orient="records"):
    result = answer_question(q["question"])

    if q["expected_file"]:  # the answer is in the documents
        answerable += 1
        expected = [name.strip() for name in q["expected_file"].split(";")]
        found = [
            doc.metadata["file"] in expected
            for doc, score in retrieve_with_scores(q["question"])
            if score >= config.MIN_SIMILARITY
        ]
        hits_1 += any(found[:1])
        hits_5 += any(found)
        if not any(found):
            print("Wrong chunks:", q["question"])
    else:  # the app should refuse
        unanswerable += 1
        if NOT_FOUND in result["answer"]:
            refused += 1
        else:
            print("Should have refused:", q["question"])

    rows.append({**q, "answer": result["answer"], "sources": result["sources"], "correct": ""})

pd.DataFrame(rows).to_csv(EVAL_DIR / "answers.csv", index=False)

print(f"\nRight file is the top result: {hits_1}/{answerable}")
print(f"Right file is in the top {config.TOP_K}:   {hits_5}/{answerable}")
print(f"Correctly refused:            {refused}/{unanswerable}")
print("Now open eval/answers.csv and mark each answer yes or no")