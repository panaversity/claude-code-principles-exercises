"""Main application."""
from fastapi import FastAPI
from .validators import validate_request

app = FastAPI()

@app.post("/api/process")
def process(data: dict):
    errors = validate_request(data)
    if errors:
        return {"errors": errors}, 400
    return {"status": "processed"}
