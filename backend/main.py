from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from rag import ask_rag
from auth import router as auth_router

app = FastAPI()


# -----------------------------
# CORS
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -----------------------------
# INCLUDE AUTH ROUTES
# -----------------------------
app.include_router(auth_router)


# -----------------------------
# MODEL
# -----------------------------
class Query(BaseModel):
    query: str


# -----------------------------
# ROUTES
# -----------------------------
@app.get("/")
def home():
    return {"message": "Government Scheme RAG API is running"}


@app.post("/ask")
def ask(q: Query):
    return {"response": ask_rag(q.query)}