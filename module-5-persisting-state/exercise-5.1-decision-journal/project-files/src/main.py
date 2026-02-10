"""Order Management System -- Main entry point."""
from fastapi import FastAPI

app = FastAPI(title="Order Management System")


@app.get("/health")
def health():
    return {"status": "ok"}
