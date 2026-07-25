from fastapi import FastAPI
from app.routes import upload, chat

app = FastAPI(title="Offline RAG Assistant")

app.include_router(upload.router)
app.include_router(chat.router)

@app.get("/")
def home():
    return {"message": "Backend running"}