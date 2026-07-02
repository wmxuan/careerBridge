import type { DashboardView } from "./types";

export const demoDashboard: DashboardView = {
  goalTitle: "转型 AI 产品经理",
  currentRole: "IoT 交付项目经理",
  targetRole: "AI 产品经理",
  weeklyHours: 12,
  deadline: "2026-10-15",
  nextAction: "确认能力迁移地图中的低置信度证据，并开始当前 P0 任务的第 1 步。",
  topGaps: [
    {
      id: "ab-ai-eval",
      code: "ai_evaluation",
      name: "AI 评测",
      category: "AI应用",
      currentLevel: 1,
      targetLevel: 3,
      confidence: 0.72,
      priority: "P0",
      migrationStatus: "NEEDS_STRENGTHENING",
      evidenceSummary: ["做过售后流程优化，但缺少 AI 方案评测证据", "JD 中 3/4 次要求效果验证"],
      recommendation: "先通过一个可评审的小型方案任务，补齐评测设计与验证闭环。"
    },
    {
      id: "ab-ai-boundary",
      code: "ai_boundary",
      name: "幻觉与异常兜底",
      category: "AI应用",
      currentLevel: 1,
      targetLevel: 2,
      confidence: 0.66,
      priority: "P0",
      migrationStatus: "INSUFFICIENT_EVIDENCE",
      evidenceSummary: ["有工单升级流程经验", "缺少 AI 异常处理显式成果"],
      recommendation: "把已有售后升级经验转译成 AI 产品的风险与兜底设计。"
    },
    {
      id: "ab-problem",
      code: "problem_definition",
      name: "问题定义与需求分析",
      category: "产品基础",
      currentLevel: 2,
      targetLevel: 3,
      confidence: 0.84,
      priority: "P1",
      migrationStatus: "TRANSLATED_TRANSFER",
      evidenceSummary: ["有跨团队问题澄清经验", "需要补一份面向 AI 方案的结构化表达"],
      recommendation: "能力基础较好，更适合作为当前任务中的联合验证能力。"
    }
  ],
  roadmap: [
    {
      id: "rm-1",
      title: "能力校准与证据确认",
      phase: "当前阶段",
      priority: "P0",
      rationale: ["低置信度能力需先确认", "直接影响任务个性化准确度"],
      estimatedHours: 2,
      outcome: "确认经历、证据与岗位能力映射"
    },
    {
      id: "rm-2",
      title: "AI 售后协助方案与评测闭环",
      phase: "当前阶段",
      priority: "P0",
      rationale: ["覆盖 AI 评测 与 异常兜底", "复用 IoT 售后背景，成本较低"],
      estimatedHours: 18,
      outcome: "形成一份可用于作品集的 AI 产品方案"
    },
    {
      id: "rm-3",
      title: "求职表达与面试故事整理",
      phase: "下一阶段",
      priority: "P1",
      rationale: ["任务通过后即可沉淀求职材料"],
      estimatedHours: 6,
      outcome: "输出作品集结构和面试讲解提纲"
    }
  ],
  activeTask: {
    id: "task-1",
    title: "为 IoT 设备售后团队设计 AI 故障协助方案",
    templateCode: "ai_product_solution",
    scenario: "面向售后工程师，设计一个用于故障问答、工单分流和风险提醒的 AI 协助产品，重点验证评测设计、异常处理和问题定义能力。",
    recommendationReason: [
      "命中当前 P0 能力缺口：AI 评测",
      "复用你的 IoT 售后与流程协同背景",
      "在 12 小时/周的预算下可于 2 周内形成完整证据"
    ],
    estimatedHours: 18,
    assistanceLevel: "A2",
    targetAbilities: ["AI 评测", "幻觉与异常兜底", "问题定义与需求分析"],
    deliverables: [
      "问题定义与范围说明",
      "核心用户与场景拆解",
      "AI 协助流程图",
      "异常与人工兜底设计",
      "测试问题集与评分规则",
      "评测结果和下一轮优化建议"
    ],
    steps: [
      {
        id: "step-1",
        title: "定义问题与目标边界",
        description: "确认用户是谁、当前故障排查哪里最耗时、哪些问题适合 AI 处理、哪些必须人工介入。",
        output: "一页问题定义卡",
        knowledge: ["如何写清用户、场景、范围", "AI 能力边界的常见判断法"],
        commonMistakes: ["把所有售后流程都纳入第一版", "没有说明 AI 不该做什么"],
        done: true
      },
      {
        id: "step-2",
        title: "设计服务流程与兜底",
        description: "梳理问答、工单升级、引用来源、拒答与人工转接逻辑。",
        output: "流程图与异常策略表",
        knowledge: ["低风险回答策略", "引用来源与人工转接设计"],
        commonMistakes: ["只有主流程，没有失败流程", "缺少高风险场景处理"],
        done: false
      },
      {
        id: "step-3",
        title: "制定评测与通过标准",
        description: "设计测试问题集、关键维度和通过阈值，证明方案可验证而不只是概念。",
        output: "评测计划与样例结果",
        knowledge: ["评测维度示例", "如何区分完整性与可靠性"],
        commonMistakes: ["只写满意度，没有任务级指标", "缺少失败案例"],
        done: false
      }
    ],
    examples: [
      {
        id: "ex-1",
        title: "企业制度知识助手",
        scenario: "帮助员工查询制度与报销规范的知识问答助手。",
        summary: "这是一个异场景参考示例，用来说明成果长什么样，而不是你的答案。",
        annotations: [
          "示例展示了如何写产品范围，而不是让你照抄业务内容",
          "示例的异常兜底部分可以帮助你理解输出粒度",
          "示例的评测表适合作为结构模板，但需要替换成售后场景"
        ]
      }
    ],
    rubricSummary: [
      "问题定义与边界 25%",
      "流程与兜底设计 25%",
      "评测设计 30%",
      "表达清晰度与证据意识 20%"
    ]
  },
  latestReview: {
    id: "review-1",
    totalScore: 72,
    passThreshold: 80,
    passed: false,
    targetLevelReached: false,
    criticalIssues: ["缺少可执行的评测问题集，尚不能证明 AI 评测能力已达到 L2。"],
    nextRequirements: [
      "补充至少 8 个覆盖正常/异常/拒答场景的测试问题",
      "明确高风险问题必须转人工的判定规则",
      "为每个评测维度增加通过标准"
    ],
    dimensions: [
      {
        code: "problem_definition",
        name: "问题定义与边界",
        score: 21,
        maxScore: 25,
        evidence: "已区分售后工程师与客服的主要使用场景。",
        issue: "没有量化第一版不覆盖的边界条件。",
        action: "补一张范围内/范围外表。"
      },
      {
        code: "fallback",
        name: "异常与人工兜底",
        score: 18,
        maxScore: 25,
        evidence: "说明了高风险故障需人工复核。",
        issue: "转人工节点不够细，缺少具体触发条件。",
        action: "补充 3 类高风险触发规则和升级路径。"
      },
      {
        code: "evaluation",
        name: "评测设计",
        score: 19,
        maxScore: 30,
        evidence: "提出了准确率和解决时长两个方向。",
        issue: "没有可执行测试集与评分标准。",
        action: "补充测试问题集、评分表和通过阈值。"
      },
      {
        code: "communication",
        name: "表达与证据",
        score: 14,
        maxScore: 20,
        evidence: "结构清楚，能说明方案思路。",
        issue: "个别结论没有回到用户原始痛点。",
        action: "在每个核心模块后补一句对应痛点。"
      }
    ]
  }
};
