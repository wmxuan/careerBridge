from app.schemas.domain import GeneratedTaskView, GenerateTaskRequest
from app.services.mock_repository import get_dashboard


def generate_task(request: GenerateTaskRequest) -> GeneratedTaskView:
    dashboard = get_dashboard()
    task = dashboard.active_task

    if "problem_definition" in request.focus_ability_codes:
        task.title = "为 B2B SaaS 团队设计 AI 需求澄清助手"
        task.scenario = "设计一个帮助售前与交付团队统一收集客户需求、识别模糊输入并生成澄清建议的 AI 产品。"
        task.recommendation_reason = [
            "优先补齐问题定义与需求分析能力",
            "仍保留你擅长的跨团队协同背景",
            "没有把 RAG 作为默认任务，而是按能力缺口切换主题"
        ]

    if request.assistance_level in {"A3", "A4"}:
        task.assistance_level = request.assistance_level
        task.rubric_summary.append("独立性验证加严")

    return task
