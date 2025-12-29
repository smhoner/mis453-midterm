from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from core import LanguageAssistant
import uvicorn

# --- Production Phase: Backend API ---

app = FastAPI(
    title="AI Language Assistant API",
    description="Detects language and translates English to German.",
    version="1.0.0"
)

print("Initializing AI Assistant...")
assistant = LanguageAssistant()

class TextRequest(BaseModel):
    text: str

class TextResponse(BaseModel):
    original_text: str
    detected_language: str
    translation: str | None = None
    target_language: str | None = None
    note: str | None = None

@app.get("/")
def read_root():
    return {"message": "Language Assistant API is ready."}

@app.post("/process", response_model=TextResponse)
def process_text(request: TextRequest):
    try:
        result = assistant.process_text(request.text)
        
        if "error" in result:
             raise HTTPException(status_code=400, detail=result["error"])
             
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
