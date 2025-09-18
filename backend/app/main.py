from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.langgraph_agent import answer_question, summarize_context
from app.ingest import ingest_file

app = FastAPI()

# CORS for local dev frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    question: str
    chat_history: list = []



@app.post("/ingest")
async def ingest_endpoint(file: UploadFile = File(...), source_name: str = Form("")):
    try:
        doc_id = await ingest_file(file, source_name)
        return {"doc_id": doc_id}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/chat")
async def chat_endpoint(req: ChatRequest):
    ans = await answer_question(req.question, req.chat_history)
    return ans

@app.get("/health")
async def health():
    return {"status": "ok"}


class SummarizeRequest(BaseModel):
    doc_id: str

@app.post("/summarize")
async def summarize_endpoint(req: SummarizeRequest):
    from app.db import collection
    # fetch all chunks for doc_id
    results = collection.query(
        where={"doc_id": req.doc_id},
        n_results=100
    )
    context = "\n".join(results["documents"][0]) if results["documents"] else ""
    summary = await summarize_context(context)
    return {"summary": summary}
