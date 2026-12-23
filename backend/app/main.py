
from fastapi import FastAPI
from app.api.routes import router
from app.database import init_db



app = FastAPI(
    title="Cloud Document Summarization Service",
    description="AI-powered PDF summarization API",
    version="1.0.0"
)

# Connect API routes
app.include_router(router)

init_db()


@app.get("/")
def home():
    return {
        "message": "Cloud Document Summarization Service is running!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
