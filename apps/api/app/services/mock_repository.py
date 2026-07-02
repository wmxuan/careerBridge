from copy import deepcopy

from app.schemas.domain import DashboardView


DEMO_DATA = {
    "goal_title": "转型 AI 产品经理",
    "current_role": "IoT 交付项目经理",
    "target_role": "AI 产品经理",
    "weekly_hours": 12,
    "deadline": "2026-10-15",
    "next_action": "确认低置信度证据，并补齐当前任务的评测设计。",
    "top_gaps": [
        {
            "id": "ab-ai-eval",
            "code": "ai_evaluation",
            "name": "AI 评测",
            "category": "AI应用",
            "current_level": 1,
            "target_level": 3,
            "confidence": 0.72,
            "priority": "P0",
            "migration_status": "NEEDS_STRENGTHENING",
            "evidence_summary": ["缺少 AI 效果验证成果", "3 份 JD 都强调评测能力"],
            "recommendation": "优先用一个可评审任务来补齐评测设计。"
        },
        {
            "id": "ab-fallback",
            "code": "ai_fallback",
            "name": "幻觉与异常兜底",
            "category": "AI应用",
            "current_level": 1,
            "target_level": 2,
            "confidence": 0.66,
            "priority": "P0",
            "migration_status": "INSUFFICIENT_EVIDENCE",
            "evidence_summary": ["有工单升级流程经验", "缺少 AI 风险控制成果"],
            "recommendation": "把售后升级经验转成 AI 异常设计与人工接管规则。"
        },
        {
            "id": "ab-problem",
            "code": "problem_definition",
            "name": "问题定义与需求分析",
            "category": "产品基础",
            "current_level": 2,
            "target_level": 3,
            "confidence": 0.84,
            "priority": "P1",
            "migration_status": "TRANSLATED_TRANSFER",
            "evidence_summary": ["有需求澄清经验", "需要补一份 AI 方案型表达成果"],
            "recommendation": "可作为当前任务的联合验证能力，不必单独先学。"
        }
    ],
    "roadmap": [
        {
            "id": "rm-1",
            "title": "确认材料与能力映射",
            "phase": "当前阶段",
            "priority": "P0",
            "rationale": ["低置信度能力需要用户确认", "直接影响后续任务匹配精度"],
            "estimated_hours": 2,
            "outcome": "修正经历与岗位要求的映射关系"
        },
        {
            "id": "rm-2",
            "title": "IoT 售后 AI 协助方案任务",
            "phase": "当前阶段",
            "priority": "P0",
            "rationale": ["覆盖评测与兜底能力", "场景贴近既有经验，执行成本低"],
            "estimated_hours": 18,
            "outcome": "形成 AI 产品方案、流程图和评测计划"
        }
    ],
    "active_task": {
        "id": "task-1",
        "title": "为 IoT 设备售后团队设计 AI 故障协助方案",
        "template_code": "ai_product_solution",
        "scenario": "设计一个用于故障问答、工单分流和风险提醒的 AI 协助产品。",
        "recommendation_reason": [
            "当前 P0 能力缺口集中在 AI 评测与兜底设计",
            "你的 IoT 售后背景可以显著降低任务启动成本",
            "两周内可形成可评审成果"
        ],
        "estimated_hours": 18,
        "assistance_level": "A2",
        "target_abilities": ["AI 评测", "幻觉与异常兜底", "问题定义与需求分析"],
        "deliverables": [
            "问题定义",
            "用户与场景拆解",
            "流程图",
            "异常与人工兜底策略",
            "测试问题集",
            "评测结果与优化建议"
        ],
        "steps": [
            {
                "id": "step-1",
                "title": "定义问题与边界",
                "description": "明确哪些故障场景适合 AI，哪些必须人工处理。",
                "output": "问题定义卡",
                "knowledge": ["AI 边界识别", "范围控制"],
                "common_mistakes": ["一开始覆盖过多场景", "没有写明范围外内容"],
                "done": True
            },
            {
                "id": "step-2",
                "title": "设计流程与兜底",
                "description": "梳理用户问题、引用来源、拒答和转人工逻辑。",
                "output": "流程图与异常策略表",
                "knowledge": ["人工接管逻辑", "高风险场景处理"],
                "common_mistakes": ["没有失败流程", "异常策略过于空泛"],
                "done": False
            }
        ],
        "examples": [
            {
                "id": "ex-1",
                "title": "企业制度知识助手",
                "scenario": "帮助员工查询制度规范的问答助手。",
                "summary": "这是帮助理解成果结构的异场景示例，不是你的任务答案。",
                "annotations": [
                    "示例展示范围定义方式",
                    "示例里的评测表可借鉴结构，但需替换为售后场景"
                ]
            }
        ],
        "rubric_summary": [
            "问题定义与边界 25%",
            "流程与兜底设计 25%",
            "评测设计 30%",
            "表达清晰度 20%"
        ]
    },
    "latest_review": {
        "id": "review-1",
        "total_score": 72,
        "pass_threshold": 80,
        "passed": False,
        "target_level_reached": False,
        "critical_issues": ["缺少测试问题集，无法证明评测设计能力已达到 L2。"],
        "next_requirements": [
            "补充至少 8 个测试问题",
            "明确转人工触发条件",
            "补一张范围内 / 范围外说明表"
        ],
        "dimensions": [
            {
                "code": "problem_definition",
                "name": "问题定义与边界",
                "score": 20,
                "max_score": 25,
                "evidence": "能说明核心用户和一线使用场景。",
                "issue": "没有清楚写出第一版不做什么。",
                "action": "补一张范围内/范围外表。"
            },
            {
                "code": "fallback",
                "name": "异常与人工兜底",
                "score": 18,
                "max_score": 25,
                "evidence": "提到高风险问题需人工复核。",
                "issue": "没有列出明确触发条件。",
                "action": "补充 3 类高风险触发规则。"
            },
            {
                "code": "evaluation",
                "name": "评测设计",
                "score": 20,
                "max_score": 30,
                "evidence": "提出了准确率和解决时长思路。",
                "issue": "没有可执行的测试问题集。",
                "action": "补齐问题集、评分标准和通过阈值。"
            },
            {
                "code": "communication",
                "name": "表达与证据",
                "score": 14,
                "max_score": 20,
                "evidence": "结构基本清楚。",
                "issue": "个别结论没有回到用户痛点。",
                "action": "为每个模块补一句对应痛点。"
            }
        ]
    },
}


def get_dashboard() -> DashboardView:
    return DashboardView.model_validate(deepcopy(DEMO_DATA))
