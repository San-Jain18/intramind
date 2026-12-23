# IntraMind

An offline assistant that answers questions from PDF documents and shows the source file and page. Built with LangChain, FAISS, BGE embeddings, Qwen2.5 (Ollama), FastAPI and Streamlit.

The PDFs in `sample_data` are fictional.

## How it works

1. **Indexing:** PDFs -> chunks -> embeddings -> FAISS
2. **Answering:** question -> similar chunks -> Qwen2.5 -> answer with sources

## Setup

Needs Python 3.10+ and [Ollama](https://ollama.com).

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
ollama pull qwen2.5:3b
cp -r sample_data data
python get_model.py
python run_pipeline.py
```

## Run

```bash
uvicorn api.main:app --port 8000
streamlit run frontend/app.py    # in a second terminal
```
