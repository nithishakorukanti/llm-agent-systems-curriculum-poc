from __future__ import annotations

from dataclasses import dataclass
from random import randint

from .schemas import AgentDecision, AgentRole, TaskRequest, TaskResult, TraceEvent


@dataclass
class OrchestrationOutput:
    result: TaskResult
    traces: list[TraceEvent]


def route_task(task: TaskRequest) -> AgentDecision:
    lower_prompt = task.prompt.lower()
    if "bug" in lower_prompt or "error" in lower_prompt or task.domain == "engineering":
        return AgentDecision(selected_role=AgentRole.REASONING, rationale="engineering reasoning path", confidence=0.86)
    if "policy" in lower_prompt or "faq" in lower_prompt or task.domain == "customer_support":
        return AgentDecision(selected_role=AgentRole.RETRIEVAL, rationale="knowledge retrieval path", confidence=0.82)
    return AgentDecision(selected_role=AgentRole.REASONING, rationale="default reasoning path", confidence=0.7)


def supervisor_flow(task: TaskRequest) -> OrchestrationOutput:
    traces: list[TraceEvent] = []

    decision = route_task(task)
    traces.append(
        TraceEvent(
            step="route",
            role=AgentRole.ROUTER,
            message=f"selected {decision.selected_role.value} ({decision.rationale})",
            latency_ms=randint(8, 18),
        )
    )

    if decision.selected_role == AgentRole.RETRIEVAL:
        draft = f"Retrieved policy-grounded response for: {task.prompt}"
        traces.append(
            TraceEvent(
                step="retrieve",
                role=AgentRole.RETRIEVAL,
                message="retrieved context snippets and citations",
                latency_ms=randint(15, 40),
            )
        )
    else:
        draft = f"Reasoned solution proposal for: {task.prompt}"
        traces.append(
            TraceEvent(
                step="reason",
                role=AgentRole.REASONING,
                message="generated structured reasoning output",
                latency_ms=randint(20, 60),
            )
        )

    quality_score = 0.92 if task.priority != "high" else 0.88
    passed_guardrail = quality_score >= 0.85

    traces.append(
        TraceEvent(
            step="quality_gate",
            role=AgentRole.QA,
            message=f"quality_score={quality_score:.2f}; passed={passed_guardrail}",
            latency_ms=randint(5, 12),
        )
    )

    result = TaskResult(
        request_id=task.request_id,
        selected_path=decision.selected_role.value,
        output=draft,
        quality_score=quality_score,
        passed_guardrail=passed_guardrail,
    )

    return OrchestrationOutput(result=result, traces=traces)
