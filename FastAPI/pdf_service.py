# FastAPI/services/pdf_service.py
import os
import shutil
from RAG_Pipeline.query_engine import RAGEngine

# Singleton Engine
rag_engine = RAGEngine()

async def upload_to_rag(file):
    temp_path = f"temp_{file.filename}"
    try:
        with open(temp_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Returns the unique hash ID
        collection_id = rag_engine.ingest_file(temp_path)
        
        return {
            "status": "success",
            "filename": file.filename,
            "collection_id": collection_id # Crucial: Send this to frontend
        }
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)

def query_rag(question: str, collection_id: str):
    return rag_engine.query(question, collection_id)