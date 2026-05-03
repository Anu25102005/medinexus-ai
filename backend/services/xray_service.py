import groq
import base64
import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(dotenv_path=Path(__file__).parent.parent / ".env")

api_key = os.getenv("GROQ_API_KEY")

async def analyze_xray(file):
    try:
        client = groq.Groq(api_key=api_key,timeout=60.0)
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
                            "text": "You are MediNexus AI, an expert medical imaging assistant. Analyze this medical image and provide: 1. Overall Assessment 2. Key Findings 3. Potential Conditions 4. Severity Level 5. Recommendations"
                        }
                    ]
                }
            ],
            max_tokens=1024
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