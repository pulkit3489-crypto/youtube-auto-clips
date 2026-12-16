from fastapi import FastAPI

app = FastAPI(title="YouTube Auto Clips")

@app.get("/")
def home():
    return {
        "status": "online",
        "message": "YouTube Auto Clips service is ready"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}
