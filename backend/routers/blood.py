from fastapi import APIRouter, File, UploadFile
from services.blood_service import analyze_blood_report

router = APIRouter()

@router.post("/analyze")
async def analyze_blood(file: UploadFile = File(...)):
    result = await analyze_blood_report(file)
    return result