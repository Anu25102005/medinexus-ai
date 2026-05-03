from fastapi import APIRouter
from pydantic import BaseModel
from services.drug_service import check_drug_interactions

router = APIRouter()

class DrugRequest(BaseModel):
    medications: list[str]

@router.post("/check")
async def check_interactions(request: DrugRequest):
    result = await check_drug_interactions(request.medications)
    return result