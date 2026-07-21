from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import router


# -----------------------------
# Application Lifespan
# -----------------------------
@asynccontextmanager
async def lifespan(app: FastAPI):
    print("🚀 OCR Backend Started")
    yield
    print("🛑 OCR Backend Stopped")


# -----------------------------
# FastAPI App
# -----------------------------
app = FastAPI(
    title="Advanced OCR Backend",
    description="""
Advanced OCR Backend powered by FastAPI and Tesseract OCR.

Features:
- Image Upload
- OCR Extraction
- Image Preprocessing
- Confidence Score
- JSON Response
""",
    version="1.0.0",
    lifespan=lifespan,
)


# -----------------------------
# CORS Configuration
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        # Replace with your deployed frontend URL
        # "https://your-app.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -----------------------------
# API Routes
# -----------------------------
app.include_router(
    router,
    prefix="/api/v1",
    tags=["OCR"],
)


# -----------------------------
# Root Endpoint
# -----------------------------
@app.get("/", tags=["Root"])
async def root():
    return {
        "message": "🚀 OCR Backend is running",
        "service": "Advanced OCR Backend",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health",
    }


# -----------------------------
# Health Check
# -----------------------------
@app.get("/health", tags=["Health"])
async def health():
    return {
        "status": "healthy",
        "service": "OCR Backend",
        "version": "1.0.0",
    }