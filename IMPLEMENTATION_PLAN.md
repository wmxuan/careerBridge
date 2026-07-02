# CareerBridge MVP Implementation Plan

## 1. 目标

交付一个可本地运行、可演示完整核心闭环的 Web MVP，覆盖：

1. 创建转型目标
2. 输入简历与多份 JD
3. 提取并确认经历与岗位能力
4. 生成能力迁移地图与优先级
5. 生成个性化成果任务
6. 展示示例、模板、步骤与评分标准
7. 提交成果并获得结构化评审
8. 更新能力与生成求职转化草稿

## 2. 架构概览

### Monorepo

- `apps/web`：Next.js 前端
- `apps/api`：FastAPI 后端
- `packages/shared`：共享类型、常量、示例数据契约

### 核心技术

- 前端：Next.js、TypeScript、Tailwind CSS、shadcn 风格组件、React Hook Form、Zod
- 后端：FastAPI、Pydantic v2、SQLAlchemy 2、Alembic
- 数据库：PostgreSQL
- 文件：本地存储 + 抽象 `StorageService`
- AI：`LLMGateway` + `MockProvider` + OpenAI 兼容 Provider

## 3. 模块划分

### 前端模块

- `marketing-shell`：首页与总览
- `goal-materials`：目标与材料输入
- `diagnosis`：能力迁移地图与确认
- `roadmap`：路线与优先级
- `task-workspace`：成果任务工作台
- `review-center`：评审与修订
- `evidence-portfolio`：证据与求职转化

### 后端模块

- `career_goals`
- `materials`
- `abilities`
- `diagnoses`
- `roadmaps`
- `task_generation`
- `submissions_reviews`
- `evidences`
- `ai_gateway`

## 4. 核心数据流

```text
CareerGoal
-> Resume / JobDescriptions
-> Parsing Workflows
-> Experience + RoleAbilityRequirement
-> UserAbility Diagnosis
-> Roadmap Prioritization
-> TaskTemplate Matching
-> GeneratedTask Personalization
-> Submission
-> Review
-> Evidence
-> Career Materials Draft
```

## 5. 关键规则边界

- 规则优先：
  - 能力等级定义
  - 差距计算
  - 优先级分层
  - 模板筛选与时间约束
  - Rubric 权重与关键缺陷
  - 能力升级条件
- AI 优先：
  - 简历事实提取
  - JD 能力提取
  - 能力标准化建议
  - 经历与能力映射建议
  - 访谈问题生成
  - 个性化任务场景生成
  - 成果语义评审
  - 求职表达草稿

## 6. 阶段划分

### 阶段一：项目骨架与静态闭环

范围：

- Monorepo 与开发工具
- Docker Compose PostgreSQL
- 前后端基础工程
- 首页、目标页、材料页、能力地图页、路线页、任务工作台、提交页、评审页
- Mock 数据完整串联

验收标准：

- 页面可访问并形成可点击闭环
- Mock Provider 模式可运行
- 前端与后端基础命令可启动

### 阶段二：核心数据模型与 API

范围：

- SQLAlchemy 模型
- Alembic 初始化迁移
- 种子数据
- REST API 基础 CRUD

验收标准：

- 数据模型区分核心对象
- 可写入目标、材料、任务、提交与评审结果
- API 文档可用

### 阶段三：简历与 JD 解析

范围：

- 文本粘贴与文件上传
- 文件文本提取
- 简历与 JD 结构化抽取
- 用户确认与修正

验收标准：

- 可展示依据、置信度和确认状态
- 解析失败时可退回手工粘贴模式

### 阶段四：能力诊断

范围：

- 标准能力模型
- 经历证据映射
- 当前等级、目标等级、迁移状态、优先级

验收标准：

- 能解释每个判断依据
- 能输出 P0/P1/P2/暂不学习

### 阶段五：任务生成引擎

范围：

- 模板匹配规则
- 任务个性化场景生成
- 示例与 Rubric 绑定
- 备选任务

验收标准：

- 不同能力缺口生成不同任务
- RAG 不会成为固定默认任务

### 阶段六：成果工作台

范围：

- 当前步骤聚焦
- 知识卡片
- 模板与示例联动
- 自动保存

验收标准：

- 用户能逐步完成任务，不被一次性信息淹没

### 阶段七：提交与评审

范围：

- 多类型成果提交
- 结构化评分
- 复评流程

验收标准：

- 评审结果含逐维度证据、问题与修改建议

### 阶段八：能力证据与求职转化

范围：

- 证据入库
- 能力升级
- 作品集/简历/面试草稿

验收标准：

- 仅基于 confirmed evidence 生成求职材料

## 7. 测试策略

- 后端单元测试：优先级、差距、模板匹配、评分计算
- Schema 测试：AI 输出与 API 响应
- 集成测试：诊断、任务生成、评审
- 前端组件测试：关键流程组件
- E2E：从目标创建到复评通过

## 8. 当前阶段执行策略

先完成阶段一和阶段二的最小可运行骨架，再逐步把解析、诊断、任务生成与评审替换成真实规则和可扩展的 Mock/AI 工作流。
