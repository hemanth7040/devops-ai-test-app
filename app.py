from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {
        "message": "Hello from DevOps AI test application"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/live")
def live():
    return {
        "status": "alive"
    }