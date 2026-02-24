from __future__ import annotations

from enum import Enum
from typing import Literal

from pydantic import BaseModel, Field


class AgentRole(str, Enum):
    ROUTER = "router"
    SUPERVISOR = "supervisor"
    RETRIEVAL = "retrieval"
    REASONING = "reasoning"
    QA = "qa"


class TaskRequest(BaseModel):
    request_id: str = Field(..., description="Stable request identifier")
    prompt: str = Field(..., min_length=5)
    domain: Literal["customer_support", "engineering", "research", "general"] = "general"
    priority: Literal["low", "medium", "high"] = "medium"


class AgentDecision(BaseModel):
    selected_role: AgentRole
    rationale: str
    confidence: float = Field(..., ge=0.0, le=1.0)


class TaskResult(BaseModel):
    request_id: str
    selected_path: str
    output: str
    quality_score: float = Field(..., ge=0.0, le=1.0)
    passed_guardrail: bool


class TraceEvent(BaseModel):
    step: str
    role: AgentRole
    message: str
    latency_ms: int = Field(..., ge=0)
