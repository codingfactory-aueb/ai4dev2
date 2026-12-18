from fastapi import FastAPI
from app.api.v1.router import api_router
app = FastAPI(title="AI CHAT API", version="1.0")

app.include_router(api_router)

@app.get("/health")
def health():
    return {"status": "ok"}