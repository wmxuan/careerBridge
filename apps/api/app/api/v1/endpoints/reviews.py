from fastapi import APIRouter

from app.schemas.domain import ReviewRequest, ReviewView
from app.services.mock_repository import get_dashboard
from app.services.review_engine import review_submission

router = APIRouter()


@router.get("/{review_id}", response_model=ReviewView)
def get_review(review_id: str) -> ReviewView:
    return get_dashboard().latest_review


@router.post("", response_model=ReviewView)
def create_review(payload: ReviewRequest) -> ReviewView:
    return review_submission(payload.submission_content)
