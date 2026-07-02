from fastapi import APIRouter

from app.schemas.domain import RoadmapItemView
from app.services.mock_repository import get_dashboard

router = APIRouter()


@router.get("/current", response_model=list[RoadmapItemView])
def get_current_roadmap() -> list[RoadmapItemView]:
    return get_dashboard().roadmap
