from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from app.service.rag_service import rag_services


class QuestionRequest(BaseModel):
    question:str

class IngestRequest(BaseModel):
    file_path:str


app = FastAPI(
        title="RAG System API",
        version="1.0.0",
)



@app.post("/ask")
def ask_question(payload:QuestionRequest):
    try:
        answer = rag_services.question(payload.question)
        return {"question": payload.question, "answer":answer}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/ingest")
def ingest_document(payload:IngestRequest):

    try:
        rag_services.ingest_document(payload.file_path)
        return {"status":"success", "message": f"Document {payload.file_path} ingested successfully."}

    except Exception as e:     
        raise HTTPException(status_code=500, detail=str(e))




























