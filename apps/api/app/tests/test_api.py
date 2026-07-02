from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_generate_non_default_task() -> None:
    response = client.post(
        "/api/v1/generated-tasks/generate",
        json={
            "focus_ability_codes": ["problem_definition"],
            "weekly_hours": 10,
            "preferred_domains": ["B2B SaaS"],
            "assistance_level": "A2",
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert "RAG" not in data["title"]
    assert "需求澄清" in data["title"]


def test_review_reward_requires_content() -> None:
    response = client.post(
        "/api/v1/reviews",
        json={"submission_content": "补充了测试问题集、转人工规则，以及范围外边界说明。"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["total_score"] >= 82
    assert data["passed"] is True
