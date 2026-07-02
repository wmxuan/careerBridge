from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

AbilityPriority = Literal["P0", "P1", "P2", "DEFERRED"]
MigrationStatus = Literal[
    "HAS_ABILITY",
    "DIRECT_TRANSFER",
    "TRANSLATED_TRANSFER",
    "NEEDS_STRENGTHENING",
    "MISSING",
    "INSUFFICIENT_EVIDENCE",
    "DEFERRED",
]
AssistanceLevel = Literal["A1", "A2", "A3", "A4"]


class AbilityView(BaseModel):
    id: str
    code: str
    name: str
    category: str
    current_level: int
    target_level: int
    confidence: float
    priority: AbilityPriority
    migration_status: MigrationStatus
    evidence_summary: list[str]
    recommendation: str


class TaskStepView(BaseModel):
    id: str
    title: str
    description: str
    output: str
    knowledge: list[str]
    common_mistakes: list[str]
    done: bool = False


class ExampleArtifactView(BaseModel):
    id: str
    title: str
    scenario: str
    summary: str
    annotations: list[str]


class GeneratedTaskView(BaseModel):
    id: str
    title: str
    template_code: str
    scenario: str
    recommendation_reason: list[str]
    estimated_hours: int
    assistance_level: AssistanceLevel
    target_abilities: list[str]
    deliverables: list[str]
    steps: list[TaskStepView]
    examples: list[ExampleArtifactView]
    rubric_summary: list[str]


class RoadmapItemView(BaseModel):
    id: str
    title: str
    phase: str
    priority: AbilityPriority
    rationale: list[str]
    estimated_hours: int
    outcome: str


class ReviewDimensionView(BaseModel):
    code: str
    name: str
    score: int
    max_score: int
    evidence: str
    issue: str
    action: str


class ReviewView(BaseModel):
    id: str
    total_score: int
    pass_threshold: int
    passed: bool
    target_level_reached: bool
    critical_issues: list[str]
    next_requirements: list[str]
    dimensions: list[ReviewDimensionView]


class DashboardView(BaseModel):
    goal_title: str
    current_role: str
    target_role: str
    weekly_hours: int
    deadline: str
    next_action: str
    top_gaps: list[AbilityView]
    roadmap: list[RoadmapItemView]
    active_task: GeneratedTaskView
    latest_review: ReviewView


class CareerGoalCreate(BaseModel):
    current_role: str
    target_role: str
    direction: str
    deadline: str
    weekly_hours: int = Field(ge=1, le=80)
    key_challenge: str


class CareerGoalView(CareerGoalCreate):
    id: str
    status: Literal["draft", "active"] = "active"


class GenerateTaskRequest(BaseModel):
    focus_ability_codes: list[str]
    weekly_hours: int = Field(ge=1)
    preferred_domains: list[str] = []
    assistance_level: AssistanceLevel = "A2"


class SubmissionPayload(BaseModel):
    content: str
    format: Literal["text", "markdown"] = "markdown"


class ReviewRequest(BaseModel):
    submission_content: str
