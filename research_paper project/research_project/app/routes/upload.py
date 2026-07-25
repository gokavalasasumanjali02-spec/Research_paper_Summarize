from fastapi import APIRouter, UploadFile, File
import os

from app.services.pdf_service import extract_text
from app.services.chunk_service import split_text
from app.services.embedding_service import get_embeddings
from app.services.rag_service import build_index, save_chunks

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/upload/")
async def upload_pdf(file: UploadFile = File(...)):

    path = os.path.join(UPLOAD_DIR, file.filename)

    with open(path, "wb") as f:
        f.write(await file.read())

    text = extract_text(path)
    chunks = split_text(text)

    embeddings = get_embeddings(chunks)

    save_chunks(chunks)
    build_index(embeddings)

    return {
        "message": "PDF processed successfully",
        "chunks": len(chunks)
    }