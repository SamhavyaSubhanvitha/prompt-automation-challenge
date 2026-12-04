import pytest
from pydantic import ValidationError

from engine.data_contracts import (
    CommerceExample,
    RiskRecord,
    CriticalityTier,
    QuantumUseCase,
    Task1EcommerceOutput,
    Task3QuantumOutput,
)


def example():
    return CommerceExample(
        use_case="Returns",
        automation="Classify request",
        benefit="Faster handling",
        human_checkpoint="Approve exceptions",
    )


def risk():
    return RiskRecord(
        risk="Bias",
        likelihood="Medium",
        impact="High",
        safeguard="Audit",
    )


def make_tiers():
    return [
        CriticalityTier(
            tier=tier,
            suitable_tasks="Tasks",
            role_of_ai="AI",
            role_of_quantum="Research",
            oversight="Human review",
        )
        for tier in ["low", "medium", "high"]
    ]


def make_quantum_examples():
    return [
        QuantumUseCase(
            domain=domain,
            real_world_problem=f"Real-world problem in {domain}",
            classical_ai_approach="Classical AI supports analysis and decisions.",
            quantum_approach="Experimental quantum or hybrid approaches may explore specialized problems.",
            maturity="Classical applications are established; quantum approaches remain experimental.",
            limitations="Hardware noise, scale, cost, and practical advantage require evaluation.",
        )
        for domain in [
            "Drug discovery",
            "Logistics",
            "Finance",
            "Manufacturing",
        ]
    ]


def make_quantum_payload():
    return {
        "introduction": "Comparison of classical AI and quantum computing.",
        "tiers": make_tiers(),
        "ai_comparison": ["AI comparison"] * 5,
        "quantum_comparison": ["Quantum comparison"] * 5,
        "real_world_examples": make_quantum_examples(),
        "conclusion": "Choose technology based on evidence.",
    }


def test_commerce_contract_requires_five_examples():
    payload = {
        "feasibility_assessment": "Feasible with limits",
        "examples": [example() for _ in range(5)],
        "risks": [risk()] * 3,
        "mitigations": ["Review", "Audit", "Monitor"],
        "conclusion": "Use bounded automation.",
    }

    assert len(Task1EcommerceOutput.model_validate(payload).examples) == 5

    payload["examples"] = [example()]

    with pytest.raises(ValidationError):
        Task1EcommerceOutput.model_validate(payload)


def test_quantum_contract_requires_all_tiers():
    result = Task3QuantumOutput.model_validate(make_quantum_payload())

    assert len(result.tiers) == 3
    assert len(result.real_world_examples) == 4


def test_quantum_contract_rejects_missing_tier():
    payload = make_quantum_payload()
    payload["tiers"] = payload["tiers"][:2]

    with pytest.raises(ValidationError):
        Task3QuantumOutput.model_validate(payload)


def test_quantum_contract_rejects_duplicate_tier():
    payload = make_quantum_payload()
    payload["tiers"][2] = CriticalityTier(
        tier="medium",
        suitable_tasks="Tasks",
        role_of_ai="AI",
        role_of_quantum="Research",
        oversight="Human review",
    )

    with pytest.raises(ValidationError):
        Task3QuantumOutput.model_validate(payload)


def test_quantum_contract_requires_four_examples():
    payload = make_quantum_payload()
    payload["real_world_examples"] = payload["real_world_examples"][:3]

    with pytest.raises(ValidationError):
        Task3QuantumOutput.model_validate(payload)


def test_quantum_contract_rejects_duplicate_domains():
    payload = make_quantum_payload()
    payload["real_world_examples"][3] = QuantumUseCase(
        domain="Finance",
        real_world_problem="Another financial problem",
        classical_ai_approach="Classical financial analysis.",
        quantum_approach="Experimental quantum optimization.",
        maturity="Experimental research.",
        limitations="Hardware and scalability limitations.",
    )

    with pytest.raises(ValidationError):
        Task3QuantumOutput.model_validate(payload)


def test_quantum_contract_rejects_missing_domain():
    payload = make_quantum_payload()
    payload["real_world_examples"] = payload["real_world_examples"][:3] + [
        QuantumUseCase(
            domain="Healthcare",
            real_world_problem="Healthcare research problem",
            classical_ai_approach="Classical analysis.",
            quantum_approach="Experimental quantum research.",
            maturity="Experimental research.",
            limitations="Hardware and scalability limitations.",
        )
    ]

    with pytest.raises(ValidationError):
        Task3QuantumOutput.model_validate(payload)
