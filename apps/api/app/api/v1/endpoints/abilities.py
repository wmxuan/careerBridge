from fastapi import APIRouter

from app.schemas.domain import AbilityView
from app.services.mock_repository import get_dashboard

router = APIRouter()


@router.get("", response_model=list[AbilityView])
def list_abilities() -> list[AbilityView]:
    return get_dashboard().top_gaps
