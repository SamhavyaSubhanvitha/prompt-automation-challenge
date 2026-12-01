from pydantic import BaseModel


class PolicyFinding(BaseModel):
    criticality: str
    risk_band: str
    human_approval_required: bool
    policy_notes: list[str]


def apply_risk_policy(task_key: str, result: BaseModel) -> dict:
    """Add deterministic guardrail metadata after the generative assessment."""
    if task_key == "clinical":
        return PolicyFinding(
            criticality="high",
            risk_band="high",
            human_approval_required=True,
            policy_notes=[
                "No diagnosis, prescribing, triage disposition or treatment decision may be made autonomously.",
                "A qualified clinician must review outputs before any clinical use.",
                "Emergency symptoms must be escalated to established emergency pathways."
            ],
        ).model_dump()
    if task_key == "commerce":
        return PolicyFinding(
            criticality="medium",
            risk_band="medium",
            human_approval_required=True,
            policy_notes=[
                "Human approval is required for refunds above configured limits, account closure and suspected fraud.",
                "Monitor recommendation quality, bias, privacy and customer complaints."
            ],
        ).model_dump()
    return PolicyFinding(
        criticality="variable",
        risk_band="experimental",
        human_approval_required=True,
        policy_notes=[
            "Quantum computing is not a general-purpose replacement for classical AI.",
            "Assess whether a concrete quantum advantage exists before selecting quantum hardware.",
            "Keep safety-critical decisions on validated, auditable systems."
        ],
    ).model_dump()
