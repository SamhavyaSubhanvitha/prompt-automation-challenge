import pytest
from pydantic import ValidationError
from engine.data_contracts import (
    CommerceExample, RiskRecord, Task1EcommerceOutput,
    Task2MedicalOutput, CriticalityTier, Task3QuantumOutput
)


def example():
    return CommerceExample(use_case="Returns", automation="Classify request",
                           benefit="Faster handling", human_checkpoint="Approve exceptions")


def risk():
    return RiskRecord(risk="Bias", likelihood="Medium", impact="High", safeguard="Audit")


def test_commerce_contract_requires_five_examples():
    payload = dict(feasibility_assessment="Feasible with limits",
                   examples=[example() for _ in range(5)],
                   risks=[risk()] * 3, mitigations=["Review", "Audit", "Monitor"],
                   conclusion="Use bounded automation.")
    assert len(Task1EcommerceOutput.model_validate(payload).examples) == 5
    payload["examples"] = [example()]
    with pytest.raises(ValidationError):
        Task1EcommerceOutput.model_validate(payload)


def test_quantum_contract_requires_all_tiers():
    tiers = [CriticalityTier(tier=t, suitable_tasks="Tasks", role_of_ai="AI", role_of_quantum="Research", oversight="Review")
             for t in ["low", "medium", "high"]]
    payload = dict(introduction="Comparison", tiers=tiers, ai_comparison=["a"]*5,
                   quantum_comparison=["q"]*5, conclusion="Hybrid approach.")
    assert len(Task3QuantumOutput.model_validate(payload).tiers) == 3
