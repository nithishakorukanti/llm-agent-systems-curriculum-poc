# LLM Agent Systems Curriculum POC

Role-aligned POC for **Content Developer & SME - LLM Agent Systems (Remote Contract)**.

This repository is designed as a practical, engineering-first module foundation for Level 6 AI Engineer delivery.

## What this POC demonstrates

- Router and Supervisor orchestration patterns for agent workflows.
- Pydantic-first contracts for state, task handoff, and result quality checks.
- Observability hooks for tracing/debugging using LangSmith and Arize Phoenix style patterns.
- Self-led lab flow that works in both notebooks and VSCode.
- Production reliability concepts: retries, guardrails, routing fallbacks, failure triage.

## Suggested module mapping

- **Module A: LLM Agent Orchestration Architectures**
  - Router vs Supervisor patterns
  - Task decomposition and delegation
  - State flow and tool-call governance
- **Module B: Production Debugging & Reliability**
  - Trace-based debugging
  - Failure taxonomy and runbook workflows
  - Robustness checks and quality thresholds

## Quick start (VSCode)

```bash
python -m venv .venv
. .venv/Scripts/activate
pip install -e .[dev]
agent-poc run --scenario supervisor
```

## Lab assets

- `labs/notebooks/01_router_supervisor_lab.ipynb`
- `labs/notebooks/02_tracing_and_debugging_lab.ipynb`
- `labs/notebooks/03_reliability_guardrails_lab.ipynb`
- `labs/vscode/lab-guide.md`

## Core code

- `src/agent_curriculum_poc/schemas.py` - Pydantic contracts
- `src/agent_curriculum_poc/orchestrator.py` - Router/Supervisor orchestration
- `src/agent_curriculum_poc/tracing.py` - Trace event model and diagnostics helpers
- `src/agent_curriculum_poc/run_demo.py` - CLI runner for practical demos

## Why this fits the brief

- Engineering-first and production-oriented, not academic-theory-only.
- Explicitly models debugging depth and reliability behaviors expected in live systems.
- Structured for SME validation and curriculum refinement with practical feasibility checks.
