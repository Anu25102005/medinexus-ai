import groq
import os
import chromadb
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(dotenv_path=Path(__file__).parent.parent / ".env")

api_key = os.getenv("GROQ_API_KEY")

# Setup ChromaDB
chroma_client = chromadb.Client()
collection = chroma_client.get_or_create_collection(name="patient_records")

async def add_record(patient_name: str, record: str):
    try:
        collection.add(
            documents=[record],
            ids=[f"{patient_name}_{len(collection.get()['ids'])}"],
            metadatas=[{"patient": patient_name}]
        )
        return {
            "message": f"Record added successfully for {patient_name}",
            "status": "success"
        }
    except Exception as e:
        return {
            "message": f"Error: {str(e)}",
            "status": "error"
        }

async def ask_question(patient_name: str, question: str):
    try:
        client = groq.Groq(api_key=api_key, timeout=60.0)

        # Search patient records
        results = collection.query(
            query_texts=[question],
            n_results=3,
            where={"patient": patient_name}
        )

        if not results["documents"][0]:
            return {
                "answer": f"No records found for {patient_name}. Please add records first.",
                "status": "success"
            }

        context = "\n".join(results["documents"][0])

        response = client.chat.completions.create(
            model="meta-llama/llama-4-scout-17b-16e-instruct",
            messages=[
                {
                    "role": "system",
                    "content": "You are MediNexus AI, a helpful medical assistant. Answer questions based on the patient's medical history provided."
                },
                {
                    "role": "user",
                    "content": f"""Patient: {patient_name}
Medical History:
{context}

Question: {question}

Provide a clear, helpful answer based on the medical history above."""
                }
            ],
            max_tokens=1000
        )

        return {
            "answer": response.choices[0].message.content,
            "status": "success"
        }
    except Exception as e:
        return {
            "answer": f"Error: {str(e)}",
            "status": "error"
        }