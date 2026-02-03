# FastAPI application with endpoints for analyzing Power BI files using Semantic Kernel and Gemini
# backend/app/main.py
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import shutil
import os
from pathlib import Path
from .core.kernel import initialize_kernel
from .core.analyzer import PBIAnalyzer
from .config import settings, AIProvider

app = FastAPI()

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000", "http://localhost:8000", "http://127.0.0.1:8000"],  # Allow both frontend ports
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize analyzer
analyzer = PBIAnalyzer()

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

@app.post("/api/analyze")
async def analyze_file(
    file: UploadFile = File(...),
    prompt: str = Form(...),
    ai_provider: str = Form(...),
    filename: str = Form(...)
):
    try:
        # Update settings based on request
        settings.AI_PROVIDER = ai_provider  # Now using string value directly
        
        # Initialize fresh analyzer with new settings
        analyzer = PBIAnalyzer()
        
        # Read the file content
        content = await file.read()

        # Analyze the file content directly
        result = await analyzer.analyze_pbix(content, prompt, filename=file.filename)
        
        return JSONResponse(content=result)
        
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": str(e)}
        )

@app.post("/api/prompt")
async def process_prompt(prompt: str = Form(...)):
    try:
        result = await analyzer.process_prompt(prompt)
        return JSONResponse(content=result)
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": str(e)}
        )