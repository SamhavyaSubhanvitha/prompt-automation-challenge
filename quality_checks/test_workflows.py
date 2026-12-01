from langchain_core.runnables import RunnableLambda
from engine.data_contracts import Task1EcommerceOutput, CommerceExample, RiskRecord
from workflows.commerce_flow import CommerceWorkflow


def fake_result(_):
    return Task1EcommerceOutput(
        feasibility_assessment="Suitable for bounded tasks.",
        examples=[CommerceExample(use_case=f"Case {i}", automation="Assist", benefit="Speed", human_checkpoint="Review")
                  for i in range(5)],
        risks=[RiskRecord(risk="Risk", likelihood="Medium", impact="Medium", safeguard="Monitor") for _ in range(3)],
        mitigations=["Test", "Audit", "Monitor"],
        conclusion="Keep exception handling with staff."
    )


def test_workflow_uses_injected_lcel_chain():
    workflow = CommerceWorkflow(chain=RunnableLambda(fake_result))
    result = workflow.run("Review ecommerce operations.")
    assert result["policy"]["human_approval_required"] is True
    assert len(result["examples"]) == 5
    assert "Feasibility" in workflow.to_markdown(result)
