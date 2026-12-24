from fastapi import FastAPI

app = FastAPI()         # my FastAPI app


@app.get("/health")     # GET request at /health
def health_check():
    return {"status": "ok"}