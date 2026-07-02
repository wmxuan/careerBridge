from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

from pydantic import BaseModel

from app.core.config import settings


class AIProvider(ABC):
    @abstractmethod
    def generate_structured(
        self,
        workflow: str,
        payload: dict[str, Any],
        schema: type[BaseModel],
    ) -> BaseModel:
        raise NotImplementedError


class MockProvider(AIProvider):
    def generate_structured(
        self,
        workflow: str,
        payload: dict[str, Any],
        schema: type[BaseModel],
    ) -> BaseModel:
        if workflow == "resume_extract":
            return schema.model_validate(
                {
                    "facts": [
                        {
                            "statement": "负责 IoT 售后交付与流程优化",
                            "source_excerpt": payload.get("text", "")[:120],
                            "confidence": 0.88,
                            "is_inferred": False,
                        }
                    ]
                }
            )

        if workflow == "jd_extract":
            return schema.model_validate(
                {
                    "abilities": [
                        {
                            "name": "AI 评测",
                            "source_excerpt": payload.get("text", "")[:120],
                            "confidence": 0.83,
                        }
                    ]
                }
            )

        raise ValueError(f"Unsupported workflow in mock provider: {workflow}")


class OpenAICompatibleProvider(AIProvider):
    def generate_structured(
        self,
        workflow: str,
        payload: dict[str, Any],
        schema: type[BaseModel],
    ) -> BaseModel:
        raise NotImplementedError(
            "OpenAI provider scaffold is present, but live calls are intentionally not wired in MVP code path yet."
        )


class LLMGateway:
    def __init__(self, provider: AIProvider | None = None) -> None:
        self.provider = provider or self._resolve_provider()

    def _resolve_provider(self) -> AIProvider:
        if settings.llm_provider == "openai" and settings.openai_api_key:
            return OpenAICompatibleProvider()
        return MockProvider()

    def generate_structured(
        self,
        workflow: str,
        payload: dict[str, Any],
        schema: type[BaseModel],
    ) -> BaseModel:
        return self.provider.generate_structured(workflow=workflow, payload=payload, schema=schema)
