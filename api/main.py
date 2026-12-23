import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from rag import answer_question

app = FastAPI(title="IntraMind")


class ChatRequest(BaseModel):
    query: str = Field(min_length=1, max_length=1000)


@app.post("/chat")
def chat(request: ChatRequest):
    try:
        return answer_question(request.query)
    except requests.RequestException as error:
        raise HTTPException(503, "The language model is not available. Is Ollama running?") from error