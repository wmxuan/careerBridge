# CareerBridge MVP

CareerBridge（转行罗盘）是一个帮助有经验职场人转型为 AI 产品经理的成果导向型 Web MVP。系统围绕“目标岗位要求 -> 用户能力画像 -> 能力缺口 -> 个性化成果任务 -> 结构化评审 -> 能力证据 -> 求职转化”闭环设计，严格避免将 RAG、Agent 或任意固定主题写死为默认任务。

## 当前状态

项目正在按阶段实现，当前仓库已经具备：

- 阶段一：前后端基础工程与静态闭环
- 阶段二：核心数据模型、API 骨架与 Alembic 初始化迁移
- 阶段三以后：解析、诊断、任务生成、评审、证据与求职转化

## 已完成内容

- Monorepo 目录与开发基线
- Next.js Web MVP 页面闭环
- FastAPI API 骨架与 Mock 领域接口
- 核心领域实体 SQLAlchemy 模型
- Alembic 初始化迁移文件
- 本地 Storage 抽象与 LLM Gateway 骨架
- AI 产品经理能力、任务模板与 Rubric 种子数据
- PostgreSQL Docker Compose 配置
- 共享类型与 Demo 数据
- 前端构建、类型检查与基础组件测试
- 后端 Python 语法编译检查

## 目录结构

```text
careerbridge/
├── apps/
│   ├── api/
│   └── web/
├── packages/
│   └── shared/
├── docs/
├── storage/
├── docker-compose.yml
├── README.md
├── IMPLEMENTATION_PLAN.md
├── TASKS.md
├── DECISIONS.md
└── .env.example
```

## 环境要求

- Node.js 20+
- pnpm 9+
- Python 3.12+
- uv
- Docker Desktop

## 启动方式

依赖安装与具体命令会随着实现进度持续更新。当前约定：

```bash
docker compose up -d
pnpm install
pnpm --filter @careerbridge/web dev
cd apps/api
uv sync
uv run alembic upgrade head
uv run uvicorn app.main:app --reload
```

## MVP原则

- 任务由能力缺口驱动，不使用固定 RAG 主流程
- `Ability`、`TaskTemplate`、`GeneratedTask`、`ExampleArtifact`、`Submission`、`ReviewRubric`、`Review`、`Evidence` 分层建模
- AI 只负责提取、标准化、解释、场景个性化与评审建议
- 规则负责等级、差距、优先级、模板筛选、评分权重和升级条件
- 无 API Key 时必须可通过 Mock Provider 完整演示

## 已知限制

- 当前仓库由文档起步，代码实现处于逐阶段补齐中
- 本地文件存储为 MVP 默认方案，后续可扩展到对象存储
- 当前环境下后端依赖安装曾受到外部网络/DNS 波动影响，因此本轮已完成代码、迁移与语法层验证，但未完成 `pytest` 运行
