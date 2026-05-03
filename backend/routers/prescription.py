from fastapi import APIRouter, File, UploadFile
from services.prescription_service import analyze_prescription

router = APIRouter()

@router.post("/analyze")
async def read_prescription(file: UploadFile = File(...)):
    result = await analyze_prescription(file)
    return result