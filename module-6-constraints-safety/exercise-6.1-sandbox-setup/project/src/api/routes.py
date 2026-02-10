"""API routes for the analytics service."""
from fastapi import APIRouter, Depends

router = APIRouter()


@router.get("/reports")
def get_reports():
    return {"reports": []}


@router.post("/reports/generate")
def generate_report(config: dict):
    return {"status": "queued"}
