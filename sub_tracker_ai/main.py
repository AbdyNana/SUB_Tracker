import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
env_path = BASE_DIR / ".env"
load_dotenv(dotenv_path=env_path)
from fastapi import FastAPI
import logging
from routers.task_router import router as task_router
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

# Setup basic logging
logging.basicConfig(level=logging.INFO)

app = FastAPI(title="SUB_Tracker AI Microservice (Clean Architecture)")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(task_router)

@app.get("/health")
def health_check():
    return {"status": "ok"}

frontend_path = BASE_DIR.parent / "frontend_web"

@app.get("/")
async def serve_index():
    return FileResponse(frontend_path / "index.html")

@app.get("/app.js")
async def serve_appjs():
    return FileResponse(frontend_path / "app.js")

app.mount("/static", StaticFiles(directory=str(frontend_path)), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
