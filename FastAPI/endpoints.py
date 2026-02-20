# FastAPI/api/endpoints.py
from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel
from FastAPI.pdf_service import upload_to_rag, query_rag

router = APIRouter()

class ChatRequest(BaseModel):
    question: str
    collection_id: str

@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")
    return await upload_to_rag(file)

@router.post("/chat")
async def chat_with_pdf(request: ChatRequest):
    try:
        # Pass both question and ID to the service
        response = query_rag(request.question, request.collection_id)
        
        # ADJUSTMENT: Wrap the string in a dictionary to provide the 'answer' key
        return {"answer": str(response)} 
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
