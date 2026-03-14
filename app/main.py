from fastapi import FastAPI

from app.config import settings

app = FastAPI(title=settings.app_name, version="0.1.0")


@app.get("/")
async def root():
    return {"message": f"안녕하세요, {settings.app_name}입니다. 무엇을 도와드릴까요?"}


@app.get("/health")
async def health():
    return {"status": "ok"}
