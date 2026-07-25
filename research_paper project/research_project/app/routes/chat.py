from fastapi import APIRouter
from pydantic import BaseModel

from app.services.embedding_service import get_embeddings
from app.services.rag_service import retrieve
from app.services.llm_service import generate_response

router = APIRouter()


class Query(BaseModel):
    question: str


@router.post("/chat/")
def chat(query: Query):

    try:
        query_embedding = get_embeddings([query.question])[0]
        print("Embedding created")

        context_chunks = retrieve(query_embedding)
        print("Retrieved chunks:", len(context_chunks))

        context = "\n".join(context_chunks)

        prompt = f"""
Use the following context to answer.

Context:
{context}

Question:
{query.question}

Answer:
"""

        answer = generate_response(prompt)
        print("LLM generated response")

        return {"answer": answer}

    except Exception as e:
        print("ERROR:", str(e))
        return {"answer": str(e)}