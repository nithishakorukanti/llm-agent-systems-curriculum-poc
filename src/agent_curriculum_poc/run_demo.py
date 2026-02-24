from __future__ import annotations

import json
from pathlib import Path

import typer
from rich import print

from .orchestrator import supervisor_flow
from .schemas import TaskRequest
from .tracing import format_trace_report

app = typer.Typer(help="Run LLM agent systems orchestration demos for curriculum labs.")


@app.command("run")
def run_demo(
    scenario: str = typer.Option("supervisor", help="Scenario type: supervisor or router"),
    prompt: str = typer.Option(
        "Investigate intermittent latency spikes in the agent service.",
        help="Prompt used for orchestration demo",
    ),
    output_file: str = typer.Option("", help="Optional path to write json output"),
) -> None:
    _ = scenario  # Current POC uses supervisor flow for both and compares trace paths in labs.

    task = TaskRequest(
        request_id="demo-001",
        prompt=prompt,
        domain="engineering",
        priority="high",
    )

    output = supervisor_flow(task)
    trace_report = format_trace_report(output.traces)

    print("[bold green]Result[/bold green]")
    print(output.result.model_dump_json(indent=2))
    print("\n[bold cyan]Trace Report[/bold cyan]")
    print(trace_report)

    if output_file:
        out_path = Path(output_file)
        payload = {
            "result": output.result.model_dump(),
            "traces": [event.model_dump() for event in output.traces],
        }
        out_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        print(f"\nSaved output to {out_path}")


if __name__ == "__main__":
    app()
