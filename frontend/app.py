import sys
from pathlib import Path

import requests
import streamlit as st

# Streamlit only looks in frontend/, so add the main folder to find config.py
sys.path.append(str(Path(__file__).parent.parent))
import config

st.title("IntraMind")
st.caption("Ask a question about the company documents")

query = st.text_input("Your question")

if query:
    try:
        with st.spinner("Searching the documents..."):
            response = requests.post(
                config.API_URL, json={"query": query}, timeout=config.LLM_TIMEOUT + 10
            )
            response.raise_for_status()
        data = response.json()
    except requests.RequestException as error:
        st.error(f"Could not get an answer. Check that the API and Ollama are running. ({error})")
    else:
        st.write(data["answer"])
        if data["sources"]:
            st.subheader("Sources")
            for source in data["sources"]:
                st.write(f"- {source['file']}, page {source['page']}")