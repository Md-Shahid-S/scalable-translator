from fastapi import FastAPI, HTTPException
from api.schemas import TranslationRequest, TranslationResponse
from src.inference import translate_text
from src.model_loader import loader
from contextlib import asynccontextmanager

# Lifespan events: The modern way to handle startup/shutdown in FastAPI
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Load model on startup (Warm up the cache)
    print("Server starting up... loading model.")
    loader.load()
    yield
    # Clean up resources if needed (not needed here, but good practice)
    print("Server shutting down.")

app = FastAPI(title="En-Fr Translation API", version="1.0", lifespan=lifespan)

@app.get("/")
def home():
    return {"message": "Translation API is running. Go to /docs for Swagger UI."}

@app.get("/health")
def health_check():
    """
    Used by Render/Docker to check if the app is alive.
    """
    return {"status": "healthy"}

@app.post("/translate", response_model=TranslationResponse)
def translate(request: TranslationRequest):
    try:
        translation = translate_text(request.text)
        return TranslationResponse(
            original_text=request.text,
            translated_text=translation
        )
    except Exception as e:
        # Log the error internally here
        print(f"Error processing request: {e}")
        raise HTTPException(status_code=500, detail="Internal Server Error")

if __name__ == "__main__":
    import uvicorn
    # Read port from config or env var in real life, hardcoded for simplicity here
    uvicorn.run("api.main:app", host="0.0.0.0", port=8000, reload=True)