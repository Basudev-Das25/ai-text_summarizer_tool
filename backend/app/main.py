#Entry point for FastAPI Application

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

#import routes
from app.routes.summarize import router as summarize_router

#initialize app
app = FastAPI(title="AI Summarization Platform")

#Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#Register Routes
app.include_router(summarize_router)

@app.get("/")
async def root():
    return {"message": "AI Summarization API is running"}