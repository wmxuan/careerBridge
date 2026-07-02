from fastapi import APIRouter

from app.schemas.domain import GeneratedTaskView, GenerateTaskRequest
from app.services.mock_repository import get_dashboard
from app.services.task_engine import generate_task

router = APIRouter()


@router.post("/generate", response_model=GeneratedTaskView)
def generate_generated_task(payload: GenerateTaskRequest) -> GeneratedTaskView:
    return generate_task(payload)


@router.get("/{task_id}", response_model=GeneratedTaskView)
def get_task(task_id: str) -> GeneratedTaskView:
    return get_dashboard().active_task
