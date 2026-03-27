from functools import lru_cache
from fastapi import FastAPI, UploadFile, File, HTTPException, Body
from fastapi.responses import JSONResponse
import shutil
import os
from services.ml_service import ml_service

app = FastAPI(title="Rule-Enforcing Notes Generator API")

@lru_cache()
def get_orchestrator():
    return ml_service.get_orchestrator()

@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    if not file.filename or not file.filename.endswith(('.txt', '.pdf')):
        raise HTTPException(status_code=400, detail="Only .txt and .pdf files are supported")
    os.makedirs("data/documents", exist_ok=True)
    file_path = f"data/documents/{file.filename}"
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    get_orchestrator().add_document(file_path)
    return {"message": "Document uploaded and processed"}

@app.post("/generate")
async def generate_notes(body: dict = Body(embed=True)):
    query = body.get("query", "")
    notes = get_orchestrator().generate_notes(query)
    return {"notes": notes}

@app.post("/feedback")
async def add_feedback(body: dict = Body(embed=True)):
    feedback = body.get("feedback", "")
    get_orchestrator().add_feedback(feedback)
    return {"message": "Feedback processed"}
