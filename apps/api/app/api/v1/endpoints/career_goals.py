from fastapi import APIRouter

from app.schemas.domain import CareerGoalCreate, CareerGoalView

router = APIRouter()


@router.post("", response_model=CareerGoalView)
def create_career_goal(payload: CareerGoalCreate) -> CareerGoalView:
    return CareerGoalView(id="goal-demo-1", **payload.model_dump())


@router.get("/{goal_id}", response_model=CareerGoalView)
def get_career_goal(goal_id: str) -> CareerGoalView:
    return CareerGoalView(
        id=goal_id,
        current_role="IoT 交付项目经理",
        target_role="AI 产品经理",
        direction="AI 应用产品 / B2B 场景",
        deadline="2026-10-15",
        weekly_hours=12,
        key_challenge="不知道哪些经验能迁移，也不知道先做什么成果",
    )
