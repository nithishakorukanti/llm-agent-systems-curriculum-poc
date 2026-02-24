# VSCode Lab Guide - LLM Agent Systems

## Lab 1: Router vs Supervisor Patterns

1. Open `labs/notebooks/01_router_supervisor_lab.ipynb`.
2. Run each cell and inspect how task routing decisions are made.
3. Modify prompt/domain and observe `selected_path` and trace events.

## Lab 2: Tracing and Debugging

1. Open `labs/notebooks/02_tracing_and_debugging_lab.ipynb`.
2. Generate trace reports for multiple scenarios.
3. Identify the slowest step and propose optimization fixes.

## Lab 3: Reliability Guardrails

1. Open `labs/notebooks/03_reliability_guardrails_lab.ipynb`.
2. Change threshold assumptions and test pass/fail behavior.
3. Draft a production runbook for failed guardrail outcomes.

## Optional CLI workflow

```bash
agent-poc run --scenario supervisor --prompt "Debug retrieval quality regression"
```
