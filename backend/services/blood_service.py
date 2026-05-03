import groq
import base64
import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(dotenv_path=Path(__file__).parent.parent / ".env")

api_key = os.getenv("GROQ_API_KEY")

async def analyze_blood_report(file):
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
                            "text": """You are MediNexus AI, an expert medical laboratory analyst.
Analyze this blood report image and provide:

1. PATIENT SUMMARY: Overview of the report
2. NORMAL VALUES: List parameters that are normal
3. ABNORMAL VALUES: List parameters outside normal range with ⚠️
4. CRITICAL FLAGS: Any dangerously high or low values with 🚨
5. POSSIBLE CONDITIONS: What the abnormal values may indicate
6. DIET & LIFESTYLE RECOMMENDATIONS: Specific advice
7. FOLLOW UP: What tests or doctor visits are recommended

Be thorough and use simple language the patient can understand."""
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