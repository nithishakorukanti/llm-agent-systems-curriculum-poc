from agent_curriculum_poc.orchestrator import supervisor_flow
from agent_curriculum_poc.schemas import TaskRequest


def test_supervisor_flow_returns_guardrailed_result():
    task = TaskRequest(
        request_id="t-001",
        prompt="Investigate reliability bug in orchestrator",
        domain="engineering",
        priority="medium",
    )

    output = supervisor_flow(task)

    assert output.result.request_id == "t-001"
    assert output.result.quality_score >= 0.85
    assert output.result.passed_guardrail is True
    assert len(output.traces) >= 3
