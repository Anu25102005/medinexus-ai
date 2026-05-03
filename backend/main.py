from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv
from routers import xray, blood, prescription, drugs, patient

load_dotenv()

app = FastAPI(title="MediNexus AI", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(xray.router, prefix="/xray", tags=["X-Ray Analyzer"])
app.include_router(blood.router, prefix="/blood", tags=["Blood Report Analyzer"])
app.include_router(prescription.router, prefix="/prescription", tags=["Prescription Reader"])
app.include_router(drugs.router, prefix="/drugs", tags=["Drug Interaction Checker"])
app.include_router(patient.router, prefix="/patient", tags=["Patient History RAG"])

@app.get("/")
def root():
    return {"message": "MediNexus AI is running ✅"}