from fastapi import FastAPI

app = FastAPI(title="Board API")

@app.get("/health")
def health():
    return {"status":"ok"}