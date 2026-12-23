from sentence_transformers import SentenceTransformer

SentenceTransformer("BAAI/bge-small-en-v1.5").save("models/bge-small-en-v1.5")
print("Saved")