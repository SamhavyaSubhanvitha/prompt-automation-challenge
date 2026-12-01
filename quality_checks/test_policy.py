
from engine.data_contracts import Task2MedicalOutput
from engine.risk_policy import apply_risk_policy


def test_clinical_policy_always_requires_human_approval():
    model = Task2MedicalOutput(
        feasibility_and_safety="Decision support only",
        advantages=["a"] * 5,
        disadvantages=["d"] * 5,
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
            "Require qualified clinician approval",
            "Conduct regular bias testing",
            "Enforce data access controls",
        ],
        conclusion="Clinician review required.",
    )

    result = apply_risk_policy("clinical", model)

    assert result["human_approval_required"] is True
    assert result["criticality"] == "high"
    assert result["risk_band"] == "high"
    assert len(result["policy_notes"]) >= 3

