from fastapi import APIRouter
from pydantic import BaseModel
from services.patient_service import add_record, ask_question

router = APIRouter()

class RecordRequest(BaseModel):
    patient_name: str
    record: str

class QuestionRequest(BaseModel):
    patient_name: str
    question: str

@router.post("/add")
async def add_patient_record(request: RecordRequest):
    result = await add_record(request.patient_name, request.record)
    return result

@router.post("/ask")
async def ask_patient_question(request: QuestionRequest):
    result = await ask_question(request.patient_name, request.question)
    return result