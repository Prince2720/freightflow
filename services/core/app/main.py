from fastapi import FastAPI

app = FastAPI(title="Core service")


@app.get("/health")
def health():
    return {"status": "ok"}
