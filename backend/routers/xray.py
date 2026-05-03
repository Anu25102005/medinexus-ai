from fastapi import APIRouter, File, UploadFile
from services.xray_service import analyze_xray

router = APIRouter()

@router.post("/analyze")
async def analyze_xray_image(file: UploadFile = File(...)):
    result = await analyze_xray(file)
    return result