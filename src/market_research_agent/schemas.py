from datetime import datetime
from enum import Enum
from pydantic import BaseModel, Field


class RunStatus(str, Enum):
    draft = "draft"
    queued = "queued"
    collecting = "collecting"
    analyzing = "analyzing"
    completed = "completed"
    failed = "failed"


class ResearchBriefCreate(BaseModel):
    company: str = Field(default="ClickPost", min_length=1, max_length=160)
    competitors: list[str] = Field(default_factory=list, max_length=30)
    geography: str = Field(default="India", max_length=120)
    time_period: str | None = Field(default=None, max_length=120)
    research_questions: list[str] = Field(default_factory=list, max_length=30)
    focus_areas: list[str] = Field(default_factory=lambda: [
        "competitors", "industry_trends", "customer_pain_points", "swot", "strategy"
    ])


class ResearchRun(BaseModel):
    id: str
    status: RunStatus
    brief: ResearchBriefCreate
    created_at: datetime
    note: str


class ResearchRunList(BaseModel):
    items: list[ResearchRun]
    total: int


class SourceDocument(BaseModel):
    id: str
    run_id: str
    source_name: str
    url: str | None = None
    title: str | None = None
    publisher: str | None = None
    published_at: datetime | None = None
    retrieved_at: datetime
    excerpt: str
    content_hash: str | None = None


class EvidenceClaim(BaseModel):
    id: str
    run_id: str
    statement: str
    category: str
    evidence_ids: list[str] = Field(default_factory=list)
    confidence: float = Field(ge=0, le=1)
    kind: str = "reported_fact"
