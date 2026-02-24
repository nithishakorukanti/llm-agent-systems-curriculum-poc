from __future__ import annotations

from dataclasses import dataclass

from .schemas import TraceEvent


@dataclass
class TraceSummary:
    total_steps: int
    total_latency_ms: int
    slowest_step: str


def summarize_traces(events: list[TraceEvent]) -> TraceSummary:
    if not events:
        return TraceSummary(total_steps=0, total_latency_ms=0, slowest_step="none")

    total = sum(event.latency_ms for event in events)
    slowest = max(events, key=lambda event: event.latency_ms)
    return TraceSummary(
        total_steps=len(events),
        total_latency_ms=total,
        slowest_step=slowest.step,
    )


def format_trace_report(events: list[TraceEvent]) -> str:
    summary = summarize_traces(events)
    lines = [
        f"steps={summary.total_steps}",
        f"total_latency_ms={summary.total_latency_ms}",
        f"slowest_step={summary.slowest_step}",
        "trace_timeline:",
    ]
    lines.extend(
        f"- {event.step} [{event.role.value}] {event.latency_ms}ms :: {event.message}"
        for event in events
    )
    return "\n".join(lines)
