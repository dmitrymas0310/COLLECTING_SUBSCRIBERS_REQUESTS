from pathlib import Path
from fastapi import FastAPI
from .api.appeals_router import router as appeals_router

app = FastAPI(title="Appeals Collector")
app.include_router(appeals_router)

@app.on_event("startup")
def ensure_data_dir():
    Path("data").mkdir(parents=True, exist_ok=True)

@app.get("/health")
def health():
    return {"status": "up"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",     # путь к объекту FastAPI
        host="0.0.0.0",
        port=8000,
        reload=True
    )
