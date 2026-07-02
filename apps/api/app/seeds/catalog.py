AI_PM_ABILITY_SEEDS = [
    {
        "code": "product_foundation",
        "name": "产品基础",
        "category": "产品基础",
        "definition": "理解用户、问题、需求、优先级和方案表达的基础能力。",
        "synonyms": ["需求分析", "产品基本功"],
    },
    {
        "code": "user_research",
        "name": "用户研究",
        "category": "用户研究",
        "definition": "能设计研究目标、对象和方法，输出对产品决策有用的洞察。",
        "synonyms": ["访谈设计", "用户洞察"],
    },
    {
        "code": "requirement_analysis",
        "name": "需求分析",
        "category": "产品基础",
        "definition": "能定义问题、范围、优先级和约束。",
        "synonyms": ["问题定义", "需求拆解"],
    },
    {
        "code": "solution_design",
        "name": "产品方案",
        "category": "产品方案",
        "definition": "能将问题转化为产品流程、页面、规则和交付方案。",
        "synonyms": ["方案设计", "PRD"],
    },
    {
        "code": "prototype_interaction",
        "name": "原型与交互",
        "category": "原型与交互",
        "definition": "能表达关键流程、页面结构与交互决策。",
        "synonyms": ["低保真原型", "交互设计"],
    },
    {
        "code": "metrics_analysis",
        "name": "产品指标与数据分析",
        "category": "数据与指标",
        "definition": "能定义目标、指标、埋点和验证方式。",
        "synonyms": ["指标体系", "数据分析"],
    },
    {
        "code": "ai_foundation",
        "name": "AI 基础认知",
        "category": "AI应用",
        "definition": "理解 LLM 能力边界、适用场景和常见风险。",
        "synonyms": ["LLM 基础", "AI 产品基础"],
    },
    {
        "code": "prompt_design",
        "name": "Prompt 设计",
        "category": "AI应用",
        "definition": "能设计、调整和评估 Prompt 以支持场景目标。",
        "synonyms": ["提示词设计", "Prompting"],
    },
    {
        "code": "rag_design",
        "name": "RAG 产品设计",
        "category": "AI应用",
        "definition": "能设计检索增强问答的产品流程、边界和验证方式。",
        "synonyms": ["检索增强", "知识问答设计"],
    },
    {
        "code": "agent_design",
        "name": "Agent 产品设计",
        "category": "AI应用",
        "definition": "能设计具备多步执行和工具调用的产品任务流。",
        "synonyms": ["智能体设计", "Agentic workflow"],
    },
    {
        "code": "ai_evaluation",
        "name": "AI 评测",
        "category": "AI应用",
        "definition": "能设计测试集、维度、阈值和复盘机制。",
        "synonyms": ["效果评测", "评测设计"],
    },
    {
        "code": "hallucination_fallback",
        "name": "幻觉与异常兜底",
        "category": "AI应用",
        "definition": "能识别高风险场景并设计拒答、转人工和异常流程。",
        "synonyms": ["异常兜底", "风险控制"],
    },
    {
        "code": "technical_understanding",
        "name": "技术理解",
        "category": "技术理解",
        "definition": "理解 API、数据流、系统集成和技术约束。",
        "synonyms": ["技术可行性", "系统理解"],
    },
    {
        "code": "project_delivery",
        "name": "项目推进",
        "category": "项目协作",
        "definition": "能推动跨团队协作、计划、风险和复盘。",
        "synonyms": ["项目管理", "协作推进"],
    },
    {
        "code": "industry_competition",
        "name": "行业与竞品分析",
        "category": "行业商业",
        "definition": "能理解行业问题、竞品方案和商业逻辑。",
        "synonyms": ["行业研究", "竞品分析"],
    },
    {
        "code": "career_expression",
        "name": "求职表达",
        "category": "求职表达",
        "definition": "能把证据转成作品集、简历和面试表达。",
        "synonyms": ["作品集表达", "简历表达"],
    },
]

TASK_TEMPLATE_SEEDS = [
    {
        "code": "ai_product_solution",
        "name": "AI 产品方案任务",
        "target_abilities": ["requirement_analysis", "ai_evaluation", "hallucination_fallback"],
        "deliverables": [
            "问题定义与目标",
            "用户与场景",
            "关键流程或原型",
            "异常与兜底设计",
            "评测方案与结果",
        ],
        "default_example_scenario": "企业制度知识助手",
    },
    {
        "code": "user_research_pack",
        "name": "用户研究任务",
        "target_abilities": ["user_research", "requirement_analysis", "career_expression"],
        "deliverables": ["研究目标", "招募标准", "访谈提纲", "洞察总结", "需求优先级表"],
        "default_example_scenario": "AI 会议纪要工具调研",
    },
]

RUBRIC_SEEDS = [
    {
        "template_code": "ai_product_solution",
        "version": "v1",
        "dimensions": [
            {"code": "problem_definition", "name": "问题定义与边界", "weight": 0.25},
            {"code": "flow_and_fallback", "name": "流程与兜底设计", "weight": 0.25},
            {"code": "evaluation", "name": "评测设计", "weight": 0.30},
            {"code": "communication", "name": "表达清晰度", "weight": 0.20},
        ],
        "pass_threshold": 80,
    }
]
