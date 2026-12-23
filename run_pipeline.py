from ingestion.chunker import chunk_docs
from ingestion.document_loader import load_pdf
from ingestion.embed_store import create_db
from ingestion.load_metadata import get_pdf_path, load_metadata

all_chunks = []

for row in load_metadata():
    path = get_pdf_path(row)
    if not path.exists():
        print("Missing:", path)
        continue

    chunks = chunk_docs(load_pdf(path))
    for chunk in chunks:
        chunk.metadata = {
            "file": path.name,
            "page": chunk.metadata["page"] + 1,  # PyMuPDF counts from 0
            "topic": row["Topic"],
            "category": row["Category"],
        }

    all_chunks.extend(chunks)
    print(f"{path.name}: {len(chunks)} chunks")

if not all_chunks:
    raise SystemExit("No chunks created. Run check.py first.")

print("\nSample chunk:\n", all_chunks[0].page_content)
print(all_chunks[0].metadata)

create_db(all_chunks)
print("\nIndex saved. Total chunks:", len(all_chunks))