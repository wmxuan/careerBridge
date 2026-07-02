from fastapi import APIRouter

from app.schemas.domain import DashboardView
from app.services.mock_repository import get_dashboard

router = APIRouter()


@router.post("", response_model=DashboardView)
def create_diagnosis() -> DashboardView:
    return get_dashboard()


@router.get("/{diagnosis_id}", response_model=DashboardView)
def get_diagnosis(diagnosis_id: str) -> DashboardView:
    return get_dashboard()
