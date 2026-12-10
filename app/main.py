from fastapi import FastAPI

from .config import settings

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG
)


@app.get("/")
def root():
    return {"message": "Bonjour de Youssef - version 2"}


@app.get("/health")
def health():
    return {"ok": True}

# TP5 - Test du filtre GitHub Actions
@app.get("/medicine")
def medicine():
    return {"message": "Medicine API is active"}