
from langchain_core.runnables import RunnableLambda
import pytest

from engine.data_contracts import (
    CriticalityTier,
    QuantumUseCase,
    Task2MedicalOutput,
    Task3QuantumOutput,
)
from engine.failure_handlers import LLMExecutionError
from workflows.clinical_flow import ClinicalWorkflow
from workflows.quantum_analysis_flow import QuantumAnalysisWorkflow


def make_clinical_result():
    return Task2MedicalOutput(
        feasibility_and_safety=(
            "Medical AI should be used as clinician-supervised decision support only."
        ),
        advantages=[f"Advantage {i}" for i in range(5)],
        disadvantages=[f"Disadvantage {i}" for i in range(5)],
        risks=[
            {
                "risk": "Incorrect output",
                "likelihood": "Medium",
                "impact": "High",
                "safeguard": "Clinician verifies every result",
            },
            {
                "risk": "Algorithmic bias",
                "likelihood": "Medium",
                "impact": "High",
                "safeguard": "Regular bias audits",
            },
            {
                "risk": "Privacy breach",
                "likelihood": "Low",
                "impact": "High",
                "safeguard": "Access controls and encryption",
            },
        ],
        mitigations=[
            "Require clinician approval",
            "Conduct bias testing",
            "Enforce access controls",
        ],
        conclusion="Clinical decisions must remain with qualified professionals.",
    )


def make_quantum_result():
    tiers = [
        CriticalityTier(
            tier=tier,
            suitable_tasks=f"Suitable {tier} criticality tasks",
            role_of_ai="Classical AI supports analysis",
            role_of_quantum="Evaluate specialized quantum applications",
            oversight="Human review and validation",
        )
        for tier in ["low", "medium", "high"]
    ]

    domains = ["Drug discovery", "Logistics", "Finance", "Manufacturing"]

    examples = [
        QuantumUseCase(
            domain=domain,
            real_world_problem=f"Real-world problem in {domain}",
            classical_ai_approach="Classical AI supports analysis and optimization.",
            quantum_approach="Experimental quantum or hybrid quantum-classical research.",
            maturity="Quantum approaches remain experimental for this use case.",
            limitations="Hardware noise, scalability, cost, and evidence of advantage.",
        )
        for domain in domains
    ]

    return Task3QuantumOutput(
        introduction="Classical AI and quantum computing have different capabilities.",
        tiers=tiers,
        ai_comparison=[f"AI comparison {i}" for i in range(5)],
        quantum_comparison=[f"Quantum comparison {i}" for i in range(5)],
        real_world_examples=examples,
        conclusion="Choose technology based on evidence and the task.",
    )


def test_clinical_workflow_enforces_high_criticality_policy():
    workflow = ClinicalWorkflow(
        chain=RunnableLambda(lambda _: make_clinical_result())
    )

    result = workflow.run("Assess a medical decision-support scenario.")

    assert result["policy"]["criticality"] == "high"
    assert result["policy"]["risk_band"] == "high"
    assert result["policy"]["human_approval_required"] is True
    assert len(result["advantages"]) == 5
    assert len(result["disadvantages"]) == 5


def test_clinical_report_includes_safety_policy():
    workflow = ClinicalWorkflow(
        chain=RunnableLambda(lambda _: make_clinical_result())
    )

    result = workflow.run("Assess a medical decision-support scenario.")
    report = workflow.to_markdown(result)

    assert "Feasibility & Safety Assessment" in report
    assert "Major Risks and Challenges" in report
    assert "qualified clinician must review" in report.lower()
    assert "Emergency symptoms" in report


def test_quantum_workflow_covers_all_criticality_tiers():
    workflow = QuantumAnalysisWorkflow(
        chain=RunnableLambda(lambda _: make_quantum_result())
    )

    result = workflow.run("Compare AI and quantum computing.")

    assert [tier["tier"] for tier in result["tiers"]] == [
        "low",
        "medium",
        "high",
    ]
    assert len(result["ai_comparison"]) == 5
    assert len(result["quantum_comparison"]) == 5
    assert len(result["real_world_examples"]) == 4
    assert result["policy"]["human_approval_required"] is True


def test_quantum_report_includes_policy_and_comparison():
    workflow = QuantumAnalysisWorkflow(
        chain=RunnableLambda(lambda _: make_quantum_result())
    )

    result = workflow.run("Compare AI and quantum computing.")
    report = workflow.to_markdown(result)

    assert "AI Technology Characteristics" in report
    assert "Quantum Computing Characteristics" in report
    assert "Real-World Industry Case Studies" in report

    for domain in ["Drug discovery", "Logistics", "Finance", "Manufacturing"]:
        assert domain in report

    assert "Low criticality" in report
    assert "Medium criticality" in report
    assert "High criticality" in report
    assert "CritiGuard Policy" in report


def test_clinical_workflow_rejects_invalid_model_output():
    workflow = ClinicalWorkflow(
        chain=RunnableLambda(lambda _: {"unexpected": "invalid response"})
    )

    with pytest.raises(LLMExecutionError):
        workflow.run("Test invalid clinical output.")


def test_clinical_workflow_wraps_unexpected_chain_error():
    def fail(_):
        raise RuntimeError("simulated internal failure")

    workflow = ClinicalWorkflow(chain=RunnableLambda(fail))

    with pytest.raises(LLMExecutionError):
        workflow.run("Assess clinical AI.")
