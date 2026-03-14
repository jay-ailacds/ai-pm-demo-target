from fastapi import FastAPI
from src.api.tasks import router as tasks_router

app = FastAPI(
    title="AI-PM Demo Target API",
    description="Sample application managed by AI PM automation agents",
    version="0.1.0",
)

app.include_router(tasks_router)


@app.get("/health")
def health_check() -> dict:
    return {"status": "healthy", "version": "0.1.0"}
