import groq
import base64
import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(dotenv_path=Path(__file__).parent.parent / ".env")

api_key = os.getenv("GROQ_API_KEY")

async def analyze_prescription(file):
    try:
        client = groq.Groq(api_key=api_key, timeout=60.0)
        contents = await file.read()
        base64_image = base64.b64encode(contents).decode("utf-8")

        response = client.chat.completions.create(
            model="meta-llama/llama-4-scout-17b-16e-instruct",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{base64_image}"
                            }
                        },
                        {
                            "type": "text",
                            "text": """You are MediNexus AI, an expert pharmacist and medical assistant.
Analyze this prescription image and provide:

1. DOCTOR DETAILS: Name, clinic, date if visible
2. PATIENT DETAILS: Name, age if visible
3. MEDICATIONS LIST:
   - Medicine name
   - Dosage (mg/ml)
   - Frequency (times per day)
   - Duration (days/weeks)
4. SPECIAL INSTRUCTIONS: Any specific directions
5. WARNINGS ⚠️: Drug interactions or side effects to watch for
6. SIMPLE EXPLANATION: Explain each medicine in simple terms
7. FOLLOW UP: When to see doctor again

Be thorough and accurate. If handwriting is unclear, mention it."""
                        }
                    ]
                }
            ],
            max_tokens=1500
        )

        return {
            "analysis": response.choices[0].message.content,
            "status": "success"
        }
    except Exception as e:
        return {
            "analysis": f"Error: {str(e)}",
            "status": "error"
        }