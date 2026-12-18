
from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="Cloud Document Summarization Service",
    description="AI-powered PDF summarization API",
    version="1.0.0"
)

# Connect API routes
app.include_router(router)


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
