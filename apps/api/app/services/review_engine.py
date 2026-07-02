from app.schemas.domain import ReviewView
from app.services.mock_repository import get_dashboard


def review_submission(submission_content: str) -> ReviewView:
    dashboard = get_dashboard()
    review = dashboard.latest_review
    content = submission_content.lower()

    bonus = 0
    if "测试" in submission_content or "评测" in submission_content:
        bonus += 6
        review.dimensions[2].score = min(review.dimensions[2].max_score, review.dimensions[2].score + 6)
        review.dimensions[2].issue = "已有评测设计基础，但仍需更明确的通过阈值。"
        review.dimensions[2].action = "为每类问题补充通过标准与失败示例。"
    if "转人工" in submission_content or "人工" in submission_content:
        bonus += 4
        review.dimensions[1].score = min(review.dimensions[1].max_score, review.dimensions[1].score + 4)
    if "范围外" in submission_content or "边界" in content:
        bonus += 4
        review.dimensions[0].score = min(review.dimensions[0].max_score, review.dimensions[0].score + 4)

    review.total_score = min(100, review.total_score + bonus)
    review.passed = review.total_score >= review.pass_threshold and bonus >= 10
    review.target_level_reached = review.passed

    if review.passed:
        review.critical_issues = []
        review.next_requirements = ["可以进入作品集草稿生成，并沉淀为 L2 级证据。"]

    return review
