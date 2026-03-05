import os
import logging
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("ArabicLinguistAPI")

# Initialize FastAPI
app = FastAPI(
    title="Arabic Linguist API",
    description="vLLM tabanlı Arapça deşifre düzeltme asistanı",
    version="1.0.0"
)

# vLLM Client (OpenAI compatible)
client = OpenAI(
    base_url=os.getenv("VLLM_BASE_URL", "http://localhost:8000/v1"),
    api_key=os.getenv("VLLM_API_KEY", "not-needed")
)

MODEL_NAME = os.getenv("VLLM_MODEL_NAME", "your-model-name")

class TranscriptionRequest(BaseModel):
    text: str

class CorrectionResponse(BaseModel):
    original_text: str
    corrected_text: str

SYSTEM_PROMPT = (
    "Sen uzman bir Arapça dilbilimcisisin. Sana verilen ses deşifre metinlerindeki (transcription) "
    "yazım hatalarını, yanlış hareke kullanımlarını ve imla bozukluklarını düzelt. "
    "Metnin orijinal anlamını ve kelime yapısını KESİNLİKLE değiştirme. "
    "Sadece düzeltilmiş metni çıktı olarak ver, hiçbir açıklama ekleme."
)

@app.post("/correct", response_model=CorrectionResponse)
async def correct_transcription(request: TranscriptionRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")

    try:
        logger.info(f"Düzeltme isteği alındı: {request.text[:50]}...")
        
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": request.text}
            ],
            temperature=0, # Kesinlik için 0
            max_tokens=1024
        )

        corrected_text = response.choices[0].message.content.strip()
        
        return CorrectionResponse(
            original_text=request.text,
            corrected_text=corrected_text
        )

    except Exception as e:
        logger.error(f"vLLM bağlantı hatası: {str(e)}")
        raise HTTPException(status_code=500, detail=f"AI model engine error: {str(e)}")

@app.get("/health")
async def health_check():
    return {"status": "healthy", "model": MODEL_NAME}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("API_PORT", 5000)))
