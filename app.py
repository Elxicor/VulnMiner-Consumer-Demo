"""Pequeña API FastAPI independiente para verificar la integración de VulnMiner."""
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}
