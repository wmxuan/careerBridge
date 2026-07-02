from __future__ import annotations

from datetime import datetime

from sqlalchemy import JSON, Boolean, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    display_name: Mapped[str] = mapped_column(String)


class CareerGoal(Base):
    __tablename__ = "career_goals"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"))
    current_role: Mapped[str] = mapped_column(String)
    target_role: Mapped[str] = mapped_column(String)
    direction: Mapped[str] = mapped_column(String)
    deadline: Mapped[str] = mapped_column(String)
    weekly_hours: Mapped[int] = mapped_column(Integer)
    status: Mapped[str] = mapped_column(String, default="active")


class Resume(Base):
    __tablename__ = "resumes"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"))
    raw_text: Mapped[str] = mapped_column(Text)
    parse_status: Mapped[str] = mapped_column(String, default="uploaded")


class Experience(Base):
    __tablename__ = "experiences"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    resume_id: Mapped[str] = mapped_column(ForeignKey("resumes.id"))
    role: Mapped[str] = mapped_column(String)
    source_excerpt: Mapped[str] = mapped_column(Text)
    responsibilities_json: Mapped[dict] = mapped_column(JSON)
    outcomes_json: Mapped[dict] = mapped_column(JSON)
    confirmed: Mapped[bool] = mapped_column(Boolean, default=False)


class JobDescription(Base):
    __tablename__ = "job_descriptions"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    career_goal_id: Mapped[str] = mapped_column(ForeignKey("career_goals.id"))
    title: Mapped[str] = mapped_column(String)
    company: Mapped[str] = mapped_column(String)
    raw_text: Mapped[str] = mapped_column(Text)
    confirmed: Mapped[bool] = mapped_column(Boolean, default=False)


class Ability(Base):
    __tablename__ = "abilities"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    code: Mapped[str] = mapped_column(String, unique=True)
    name: Mapped[str] = mapped_column(String)
    category: Mapped[str] = mapped_column(String)
    definition: Mapped[str] = mapped_column(Text)
    synonyms_json: Mapped[list] = mapped_column(JSON)
    level_schema_json: Mapped[dict] = mapped_column(JSON)


class RoleAbilityRequirement(Base):
    __tablename__ = "role_ability_requirements"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    career_goal_id: Mapped[str] = mapped_column(ForeignKey("career_goals.id"))
    ability_id: Mapped[str] = mapped_column(ForeignKey("abilities.id"))
    frequency: Mapped[float] = mapped_column(Float)
    importance: Mapped[float] = mapped_column(Float)
    target_level: Mapped[int] = mapped_column(Integer)
    sources_json: Mapped[dict] = mapped_column(JSON)


class UserAbility(Base):
    __tablename__ = "user_abilities"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"))
    ability_id: Mapped[str] = mapped_column(ForeignKey("abilities.id"))
    current_level: Mapped[int] = mapped_column(Integer)
    target_level: Mapped[int] = mapped_column(Integer)
    confidence: Mapped[float] = mapped_column(Float)
    migration_status: Mapped[str] = mapped_column(String)


class Evidence(Base):
    __tablename__ = "evidences"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"))
    ability_id: Mapped[str] = mapped_column(ForeignKey("abilities.id"))
    type: Mapped[str] = mapped_column(String)
    excerpt: Mapped[str] = mapped_column(Text)
    quality: Mapped[float] = mapped_column(Float)
    confirmed: Mapped[bool] = mapped_column(Boolean, default=False)


class DiagnosisRun(Base):
    __tablename__ = "diagnosis_runs"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"))
    career_goal_id: Mapped[str] = mapped_column(ForeignKey("career_goals.id"))
    status: Mapped[str] = mapped_column(String)
    result_json: Mapped[dict] = mapped_column(JSON)


class Roadmap(Base):
    __tablename__ = "roadmaps"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"))
    career_goal_id: Mapped[str] = mapped_column(ForeignKey("career_goals.id"))
    status: Mapped[str] = mapped_column(String)


class RoadmapTask(Base):
    __tablename__ = "roadmap_tasks"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    roadmap_id: Mapped[str] = mapped_column(ForeignKey("roadmaps.id"))
    ability_id: Mapped[str] = mapped_column(ForeignKey("abilities.id"))
    generated_task_id: Mapped[str | None] = mapped_column(ForeignKey("generated_tasks.id"), nullable=True)
    priority: Mapped[str] = mapped_column(String)
    order_no: Mapped[int] = mapped_column(Integer)


class TaskTemplate(Base):
    __tablename__ = "task_templates"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    code: Mapped[str] = mapped_column(String, unique=True)
    name: Mapped[str] = mapped_column(String)
    ability_map_json: Mapped[dict] = mapped_column(JSON)
    structure_json: Mapped[dict] = mapped_column(JSON)
    version: Mapped[str] = mapped_column(String)


class GeneratedTask(Base):
    __tablename__ = "generated_tasks"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"))
    template_id: Mapped[str] = mapped_column(ForeignKey("task_templates.id"))
    title: Mapped[str] = mapped_column(String)
    scenario_json: Mapped[dict] = mapped_column(JSON)
    deliverables_json: Mapped[list] = mapped_column(JSON)
    status: Mapped[str] = mapped_column(String, default="proposed")


class ExampleArtifact(Base):
    __tablename__ = "example_artifacts"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    template_id: Mapped[str] = mapped_column(ForeignKey("task_templates.id"))
    title: Mapped[str] = mapped_column(String)
    scenario: Mapped[str] = mapped_column(String)
    annotations_json: Mapped[list] = mapped_column(JSON)


class TaskStep(Base):
    __tablename__ = "task_steps"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    generated_task_id: Mapped[str] = mapped_column(ForeignKey("generated_tasks.id"))
    order_no: Mapped[int] = mapped_column(Integer)
    instructions_json: Mapped[dict] = mapped_column(JSON)
    state_json: Mapped[dict] = mapped_column(JSON)


class ReviewRubric(Base):
    __tablename__ = "review_rubrics"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    template_id: Mapped[str] = mapped_column(ForeignKey("task_templates.id"))
    version: Mapped[str] = mapped_column(String)
    dimensions_json: Mapped[list] = mapped_column(JSON)
    thresholds_json: Mapped[dict] = mapped_column(JSON)


class Submission(Base):
    __tablename__ = "submissions"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    generated_task_id: Mapped[str] = mapped_column(ForeignKey("generated_tasks.id"))
    version: Mapped[int] = mapped_column(Integer)
    content_json: Mapped[dict] = mapped_column(JSON)
    status: Mapped[str] = mapped_column(String, default="submitted")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Review(Base):
    __tablename__ = "reviews"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    submission_id: Mapped[str] = mapped_column(ForeignKey("submissions.id"))
    rubric_id: Mapped[str] = mapped_column(ForeignKey("review_rubrics.id"))
    status: Mapped[str] = mapped_column(String)
    scores_json: Mapped[dict] = mapped_column(JSON)
    feedback_json: Mapped[dict] = mapped_column(JSON)


class ReviewScore(Base):
    __tablename__ = "review_scores"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    review_id: Mapped[str] = mapped_column(ForeignKey("reviews.id"))
    dimension_code: Mapped[str] = mapped_column(String)
    score: Mapped[int] = mapped_column(Integer)
    evidence_excerpt: Mapped[str] = mapped_column(Text)
