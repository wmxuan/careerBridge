from pydantic import BaseModel


class ExtractedFact(BaseModel):
    statement: str
    source_excerpt: str
    confidence: float
    is_inferred: bool


class ResumeExtractResult(BaseModel):
    facts: list[ExtractedFact]


class JDAbilityCandidate(BaseModel):
    name: str
    source_excerpt: str
    confidence: float


class JDExtractResult(BaseModel):
    abilities: list[JDAbilityCandidate]
