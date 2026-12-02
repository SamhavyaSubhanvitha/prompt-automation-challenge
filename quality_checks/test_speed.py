
import time

from langchain_core.runnables import RunnableLambda

from quality_checks.test_workflows import fake_result
from workflows.commerce_flow import CommerceWorkflow


def test_mocked_workflow_is_fast():
    """Measure local workflow overhead without network latency."""
    workflow = CommerceWorkflow(
        chain=RunnableLambda(fake_result)
    )

    start = time.perf_counter()
    result = workflow.run("Review ecommerce operations.")
    elapsed = time.perf_counter() - start

    assert result["policy"]["human_approval_required"] is True
    assert len(result["examples"]) == 5
    assert elapsed < 0.5


def test_mocked_workflow_completes_repeated_runs():
    """Check that repeated local executions remain functional."""
    workflow = CommerceWorkflow(
        chain=RunnableLambda(fake_result)
    )

    durations = []

    for _ in range(10):
        start = time.perf_counter()
        result = workflow.run("Review ecommerce operations.")
        durations.append(time.perf_counter() - start)

        assert len(result["examples"]) == 5

    average_duration = sum(durations) / len(durations)

    assert average_duration < 0.5
