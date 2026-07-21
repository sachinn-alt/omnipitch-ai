import os
import logging
from pathlib import Path
from fastapi import FastAPI, Query, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse, FileResponse
from fastapi.staticfiles import StaticFiles

from config import settings
from llm_service import stream_deck_generation, regenerate_single_slide, generate_vc_qa, generate_cold_email

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("omnipitch")

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="Full-stack AI Pitch Deck & Architecture Synthesizer backend."
)

# CORS setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Path to static frontend directory
FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"

@app.get("/api/health")
def health_check():
    """Returns application health status and environment configuration summary."""
    groq_key = settings.GROQ_API_KEY.strip()
    openai_key = settings.OPENAI_API_KEY.strip()
    
    if groq_key:
        provider = f"Groq ({settings.LLM_MODEL or 'llama-3.3-70b-versatile'})"
    elif openai_key:
        provider = f"OpenAI ({settings.LLM_MODEL or 'gpt-4o-mini'})"
    else:
        provider = "Demo Mode (Mock SSE Stream)"
        
    return {
        "status": "online",
        "service": settings.PROJECT_NAME,
        "version": settings.VERSION,
        "llm_provider": provider,
        "security": "API keys secured on backend .env"
    }

@app.get("/api/stream-deck")
async def stream_pitch_deck(idea: str = Query(..., min_length=2, description="The business or product idea")):
    """
    Server-Sent Events (SSE) endpoint that streams the AI pitch deck generation live to the browser.
    """
    try:
        return StreamingResponse(
            stream_deck_generation(idea),
            media_type="text/event-stream",
            headers={
                "Cache-Control": "no-cache",
                "Connection": "keep-alive",
                "X-Accel-Buffering": "no"
            }
        )
    except Exception as e:
        logger.error(f"Error in streaming endpoint: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/regenerate-card")
def api_regenerate_card(idea: str = Query(...), slide_key: str = Query(...)):
    """Regenerates a single target slide/card."""
    try:
        data = regenerate_single_slide(idea, slide_key)
        return {"slide_key": slide_key, "data": data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/vc-qa")
def api_vc_qa(idea: str = Query(...)):
    """Generates VC Q&A mock interview questions."""
    try:
        return {"idea": idea, "questions": generate_vc_qa(idea)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/cold-email")
def api_cold_email(idea: str = Query(...), tagline: str = "", problem: str = "", solution: str = ""):
    """Generates structured investor cold email."""
    try:
        return generate_cold_email(idea, tagline, problem, solution)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Mount static frontend files if directory exists
if FRONTEND_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(FRONTEND_DIR)), name="static")

    @app.get("/")
    async def serve_index():
        index_file = FRONTEND_DIR / "index.html"
        if index_file.exists():
            return FileResponse(str(index_file))
        return {"message": "Frontend index.html not found"}

if __name__ == "__main__":
    import uvicorn
    logger.info(f"Starting {settings.PROJECT_NAME} on {settings.HOST}:{settings.PORT}")
    uvicorn.run("main:app", host=settings.HOST, port=settings.PORT, reload=True)
