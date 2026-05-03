import groq
import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(dotenv_path=Path(__file__).parent.parent / ".env")

api_key = os.getenv("GROQ_API_KEY")

async def check_drug_interactions(medications: list):
    try:
        client = groq.Groq(api_key=api_key, timeout=60.0)
        
        drug_list = ", ".join(medications)

        response = client.chat.completions.create(
            model="meta-llama/llama-4-scout-17b-16e-instruct",
            messages=[
                {
                    "role": "user",
                    "content": f"""You are MediNexus AI, an expert clinical pharmacist.
Check the interactions between these medications: {drug_list}

Provide:
1. INDIVIDUAL DRUGS: Brief description of each medication
2. INTERACTIONS FOUND:
   - Drug pair
   - Severity: 🟢 Safe / 🟡 Moderate / 🔴 Dangerous
   - What happens when combined
3. OVERALL SAFETY RATING: Safe / Caution / Dangerous
4. RECOMMENDATIONS: What the patient should do
5. ALTERNATIVES: Safer substitutes if dangerous interaction found

Be clear and use simple language."""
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