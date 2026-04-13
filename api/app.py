from fastapi import FastAPI
from orchestrator.orchestrator import run_system

app = FastAPI()

@app.get("/")
def home():
    return {"message": "AIONEXUS AI OS Running 🚀"}

@app.get("/insights")
def insights():
    return run_system()

@app.get("/chat")
def chat(query: str):
    return {"response": run_system(query)}