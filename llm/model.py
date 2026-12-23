import requests

import config

NOT_FOUND = "I couldn't find this in the company documents."

PROMPT = """You are a helpful company assistant.
Answer the question using ONLY the context below.

- Be clear and simple, as if explaining to a colleague.
- Do not make up information.
- If the answer is not in the context, say: "{not_found}"

Context:
{context}

Question:
{query}

Answer:
"""


def generate(context, query):
    prompt = PROMPT.format(not_found=NOT_FOUND, context=context, query=query)
    response = requests.post(
        config.OLLAMA_URL,
        json={
            "model": config.LLM_MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": 0},
        },
        timeout=config.LLM_TIMEOUT,
    )
    response.raise_for_status()
    return response.json()["response"].strip()