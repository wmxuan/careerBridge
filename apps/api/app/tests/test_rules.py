from app.schemas.domain import GenerateTaskRequest
from app.services.review_engine import review_submission
from app.services.task_engine import generate_task


def test_task_generation_changes_with_ability_gap() -> None:
    task = generate_task(
        GenerateTaskRequest(
            focus_ability_codes=["problem_definition"],
            weekly_hours=8,
            preferred_domains=["B2B SaaS"],
            assistance_level="A2",
        )
    )
    assert "需求澄清助手" in task.title
    assert "RAG" not in task.title


def test_examples_are_not_user_task() -> None:
    task = generate_task(
        GenerateTaskRequest(
            focus_ability_codes=["ai_evaluation"],
            weekly_hours=12,
            preferred_domains=["IoT"],
            assistance_level="A2",
        )
    )
    assert task.examples[0].scenario != task.scenario


def test_review_score_increases_only_with_required_elements() -> None:
    review = review_submission("这里只写了一个概念说明，没有测试、没有转人工、没有边界。")
    assert review.passed is False
