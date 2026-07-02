"""initial schema

Revision ID: 20260702_0001
Revises:
Create Date: 2026-07-02 14:00:00
"""

from __future__ import annotations

from alembic import op
import sqlalchemy as sa


revision = "20260702_0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "users",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("email", sa.String(), nullable=False, unique=True),
        sa.Column("display_name", sa.String(), nullable=False),
    )
    op.create_table(
        "career_goals",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("user_id", sa.String(), sa.ForeignKey("users.id"), nullable=False),
        sa.Column("current_role", sa.String(), nullable=False),
        sa.Column("target_role", sa.String(), nullable=False),
        sa.Column("direction", sa.String(), nullable=False),
        sa.Column("deadline", sa.String(), nullable=False),
        sa.Column("weekly_hours", sa.Integer(), nullable=False),
        sa.Column("status", sa.String(), nullable=False, server_default="active"),
    )
    op.create_table(
        "resumes",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("user_id", sa.String(), sa.ForeignKey("users.id"), nullable=False),
        sa.Column("raw_text", sa.Text(), nullable=False),
        sa.Column("parse_status", sa.String(), nullable=False, server_default="uploaded"),
    )
    op.create_table(
        "experiences",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("resume_id", sa.String(), sa.ForeignKey("resumes.id"), nullable=False),
        sa.Column("role", sa.String(), nullable=False),
        sa.Column("source_excerpt", sa.Text(), nullable=False),
        sa.Column("responsibilities_json", sa.JSON(), nullable=False),
        sa.Column("outcomes_json", sa.JSON(), nullable=False),
        sa.Column("confirmed", sa.Boolean(), nullable=False, server_default=sa.false()),
    )
    op.create_table(
        "job_descriptions",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("career_goal_id", sa.String(), sa.ForeignKey("career_goals.id"), nullable=False),
        sa.Column("title", sa.String(), nullable=False),
        sa.Column("company", sa.String(), nullable=False),
        sa.Column("raw_text", sa.Text(), nullable=False),
        sa.Column("confirmed", sa.Boolean(), nullable=False, server_default=sa.false()),
    )
    op.create_table(
        "abilities",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("code", sa.String(), nullable=False, unique=True),
        sa.Column("name", sa.String(), nullable=False),
        sa.Column("category", sa.String(), nullable=False),
        sa.Column("definition", sa.Text(), nullable=False),
        sa.Column("synonyms_json", sa.JSON(), nullable=False),
        sa.Column("level_schema_json", sa.JSON(), nullable=False),
    )
    op.create_table(
        "role_ability_requirements",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("career_goal_id", sa.String(), sa.ForeignKey("career_goals.id"), nullable=False),
        sa.Column("ability_id", sa.String(), sa.ForeignKey("abilities.id"), nullable=False),
        sa.Column("frequency", sa.Float(), nullable=False),
        sa.Column("importance", sa.Float(), nullable=False),
        sa.Column("target_level", sa.Integer(), nullable=False),
        sa.Column("sources_json", sa.JSON(), nullable=False),
    )
    op.create_table(
        "user_abilities",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("user_id", sa.String(), sa.ForeignKey("users.id"), nullable=False),
        sa.Column("ability_id", sa.String(), sa.ForeignKey("abilities.id"), nullable=False),
        sa.Column("current_level", sa.Integer(), nullable=False),
        sa.Column("target_level", sa.Integer(), nullable=False),
        sa.Column("confidence", sa.Float(), nullable=False),
        sa.Column("migration_status", sa.String(), nullable=False),
    )
    op.create_table(
        "evidences",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("user_id", sa.String(), sa.ForeignKey("users.id"), nullable=False),
        sa.Column("ability_id", sa.String(), sa.ForeignKey("abilities.id"), nullable=False),
        sa.Column("type", sa.String(), nullable=False),
        sa.Column("excerpt", sa.Text(), nullable=False),
        sa.Column("quality", sa.Float(), nullable=False),
        sa.Column("confirmed", sa.Boolean(), nullable=False, server_default=sa.false()),
    )
    op.create_table(
        "diagnosis_runs",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("user_id", sa.String(), sa.ForeignKey("users.id"), nullable=False),
        sa.Column("career_goal_id", sa.String(), sa.ForeignKey("career_goals.id"), nullable=False),
        sa.Column("status", sa.String(), nullable=False),
        sa.Column("result_json", sa.JSON(), nullable=False),
    )
    op.create_table(
        "roadmaps",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("user_id", sa.String(), sa.ForeignKey("users.id"), nullable=False),
        sa.Column("career_goal_id", sa.String(), sa.ForeignKey("career_goals.id"), nullable=False),
        sa.Column("status", sa.String(), nullable=False),
    )
    op.create_table(
        "task_templates",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("code", sa.String(), nullable=False, unique=True),
        sa.Column("name", sa.String(), nullable=False),
        sa.Column("ability_map_json", sa.JSON(), nullable=False),
        sa.Column("structure_json", sa.JSON(), nullable=False),
        sa.Column("version", sa.String(), nullable=False),
    )
    op.create_table(
        "generated_tasks",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("user_id", sa.String(), sa.ForeignKey("users.id"), nullable=False),
        sa.Column("template_id", sa.String(), sa.ForeignKey("task_templates.id"), nullable=False),
        sa.Column("title", sa.String(), nullable=False),
        sa.Column("scenario_json", sa.JSON(), nullable=False),
        sa.Column("deliverables_json", sa.JSON(), nullable=False),
        sa.Column("status", sa.String(), nullable=False, server_default="proposed"),
    )
    op.create_table(
        "roadmap_tasks",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("roadmap_id", sa.String(), sa.ForeignKey("roadmaps.id"), nullable=False),
        sa.Column("ability_id", sa.String(), sa.ForeignKey("abilities.id"), nullable=False),
        sa.Column("generated_task_id", sa.String(), sa.ForeignKey("generated_tasks.id"), nullable=True),
        sa.Column("priority", sa.String(), nullable=False),
        sa.Column("order_no", sa.Integer(), nullable=False),
    )
    op.create_table(
        "example_artifacts",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("template_id", sa.String(), sa.ForeignKey("task_templates.id"), nullable=False),
        sa.Column("title", sa.String(), nullable=False),
        sa.Column("scenario", sa.String(), nullable=False),
        sa.Column("annotations_json", sa.JSON(), nullable=False),
    )
    op.create_table(
        "task_steps",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("generated_task_id", sa.String(), sa.ForeignKey("generated_tasks.id"), nullable=False),
        sa.Column("order_no", sa.Integer(), nullable=False),
        sa.Column("instructions_json", sa.JSON(), nullable=False),
        sa.Column("state_json", sa.JSON(), nullable=False),
    )
    op.create_table(
        "review_rubrics",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("template_id", sa.String(), sa.ForeignKey("task_templates.id"), nullable=False),
        sa.Column("version", sa.String(), nullable=False),
        sa.Column("dimensions_json", sa.JSON(), nullable=False),
        sa.Column("thresholds_json", sa.JSON(), nullable=False),
    )
    op.create_table(
        "submissions",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("generated_task_id", sa.String(), sa.ForeignKey("generated_tasks.id"), nullable=False),
        sa.Column("version", sa.Integer(), nullable=False),
        sa.Column("content_json", sa.JSON(), nullable=False),
        sa.Column("status", sa.String(), nullable=False, server_default="submitted"),
        sa.Column("created_at", sa.DateTime(), nullable=False),
    )
    op.create_table(
        "reviews",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("submission_id", sa.String(), sa.ForeignKey("submissions.id"), nullable=False),
        sa.Column("rubric_id", sa.String(), sa.ForeignKey("review_rubrics.id"), nullable=False),
        sa.Column("status", sa.String(), nullable=False),
        sa.Column("scores_json", sa.JSON(), nullable=False),
        sa.Column("feedback_json", sa.JSON(), nullable=False),
    )
    op.create_table(
        "review_scores",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("review_id", sa.String(), sa.ForeignKey("reviews.id"), nullable=False),
        sa.Column("dimension_code", sa.String(), nullable=False),
        sa.Column("score", sa.Integer(), nullable=False),
        sa.Column("evidence_excerpt", sa.Text(), nullable=False),
    )


def downgrade() -> None:
    for table in [
        "review_scores",
        "reviews",
        "submissions",
        "review_rubrics",
        "task_steps",
        "example_artifacts",
        "roadmap_tasks",
        "generated_tasks",
        "task_templates",
        "roadmaps",
        "diagnosis_runs",
        "evidences",
        "user_abilities",
        "role_ability_requirements",
        "abilities",
        "job_descriptions",
        "experiences",
        "resumes",
        "career_goals",
        "users",
    ]:
        op.drop_table(table)
