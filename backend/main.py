
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.routes.chat import router as chat_router

# Create FastAPI application
app = FastAPI(
    title="Miru AI API",
    description="Backend API for Miru AI Assistant",
    version="1.0.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to Miru AI Backend"
    }

# Health check endpoint
@app.get("/health")
def health():
    return {
        "status": "Backend is running"
    }

# Register chat router
app.include_router(chat_router)
