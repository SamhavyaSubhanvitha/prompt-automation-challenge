import time
from langchain_core.runnables import RunnableLambda
from quality_checks.test_workflows import fake_result
from workflows.commerce_flow import CommerceWorkflow


def test_mocked_workflow_is_fast():
    workflow = CommerceWorkflow(chain=RunnableLambda(fake_result))
    start = time.perf_counter()
    workflow.run("Review ecommerce operations.")
    assert time.perf_counter() - start < 0.5
