from fastapi import FastAPI

app = FastAPI(
    title="CloudOps Copilot API",
    description="Agentic RAG chatbot for cloud infrastructure management",
    version="0.1.0",
)


@app.get("/")
def root():
    return {
        "message": "CloudOps Copilot API is running",
        "status": "ok",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
    }