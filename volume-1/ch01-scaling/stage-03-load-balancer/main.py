import os 

from fastapi import FastAPI

app = FastAPI()

SERVER_ID = os.getenv("SERVER_ID", "unknown")

@app.get("/")
def home():
    return {
        "message": "Request processed successfully",
        "server":SERVER_ID
    }

@app.get("/health")
def health():
    return{
        "status":"healty",
        "server":SERVER_ID
    }