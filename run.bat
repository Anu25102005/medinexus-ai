@echo off
echo Starting MediNexus AI...

start cmd /k "cd backend && venv\Scripts\activate && uvicorn main:app --reload"

timeout /t 3

start cmd /k "cd frontend && npm start"

echo MediNexus AI is starting...