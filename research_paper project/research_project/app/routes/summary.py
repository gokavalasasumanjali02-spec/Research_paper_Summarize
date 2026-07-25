from fastapi import APIRouter
from app.services.llm_service import generate_response

router = APIRouter()

@router.post("/summary/")
def summarize(text: str):

    prompt = f"""
Summarize this research paper:

{text}
"""

    return {
        "summary": generate_response(prompt)
    }