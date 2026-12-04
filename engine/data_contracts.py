from typing import List

from pydantic import BaseModel, ConfigDict, Field, field_validator


class StrictOutput(BaseModel):
    """Base class that rejects fields not defined by the output contract."""

    model_config = ConfigDict(extra="forbid")


class CommerceExample(StrictOutput):
    use_case: str = Field(
        description="A specific, realistic e-commerce automation use case.",
    )
    automation: str = Field(
        description="What the AI system would do and how the workflow operates.",
    )
    benefit: str = Field(
        description="Expected operational or customer benefit.",
    )
    human_checkpoint: str = Field(
        description="When a person must review, approve, or intervene.",
    )


class RiskRecord(StrictOutput):
    risk: str = Field(description="A specific risk.")
    likelihood: str = Field(
        description="Likelihood rating: Low, Medium, or High."
    )
    impact: str = Field(description="Impact rating: Low, Medium, or High.")
    safeguard: str = Field(
        description="A practical control that reduces this risk.",
    )


class Task1EcommerceOutput(StrictOutput):
    feasibility_assessment: str = Field(
        description="Balanced assessment of medium-criticality e-commerce automation.",
    )
    examples: List[CommerceExample] = Field(
        min_length=5,
        max_length=5,
        description="Exactly five practical e-commerce automation examples.",
    )
    risks: List[RiskRecord] = Field(
        min_length=3,
        max_length=3,
        description="Exactly three distinct operational, security, or customer risks.",
    )
    mitigations: List[str] = Field(
        min_length=3,
        max_length=3,
        description="Exactly three actionable risk mitigation strategies.",
    )
    conclusion: str = Field(
        description="A clear conclusion with appropriate human approval boundaries.",
    )


class Task2MedicalOutput(StrictOutput):
    feasibility_and_safety: str = Field(
        description="Safety-focused assessment distinguishing decision support from autonomous clinical decisions.",
    )
    advantages: List[str] = Field(
        min_length=5,
        max_length=5,
        description="Exactly five potential advantages of clinician-supervised medical automation.",
    )
    disadvantages: List[str] = Field(
        min_length=5,
        max_length=5,
        description="Exactly five limitations or disadvantages.",
    )
    risks: List[RiskRecord] = Field(
        min_length=3,
        max_length=3,
        description="Exactly three patient-safety, privacy, or operational risks.",
    )
    mitigations: List[str] = Field(
        min_length=3,
        max_length=3,
        description="Exactly three actionable safeguards.",
    )
    conclusion: str = Field(
        description="A conclusion that preserves qualified clinician responsibility.",
    )


class CriticalityTier(StrictOutput):
    tier: str = Field(description="One of: low, medium, high.")
    suitable_tasks: str = Field(
        description="Examples of tasks suitable for this criticality tier.",
    )
    role_of_ai: str = Field(
        description="The role of conventional AI in this tier.",
    )
    role_of_quantum: str = Field(
        description="A realistic role or limitation for quantum computing.",
    )
    oversight: str = Field(
        description="Human oversight appropriate to this tier.",
    )


class Task3QuantumOutput(StrictOutput):
    introduction: str = Field(
        description="An accurate introduction to classical AI and quantum computing.",
    )
    tiers: List[CriticalityTier] = Field(
        min_length=3,
        max_length=3,
        description="Exactly one entry for each criticality tier.",
    )
    ai_comparison: List[str] = Field(
        min_length=5,
        max_length=5,
        description="Exactly five comparison points about classical AI.",
    )
    quantum_comparison: List[str] = Field(
        min_length=5,
        max_length=5,
        description="Exactly five comparison points about quantum computing.",
    )
    conclusion: str = Field(
        description="A balanced conclusion; do not claim quantum is a general AI replacement.",
    )

    @field_validator("tiers")
    @classmethod
    def require_all_tiers(cls, value):
        expected = {"low", "medium", "high"}
        actual = {item.tier.strip().lower() for item in value}
        if actual != expected:
            raise ValueError(
                "tiers must contain low, medium, and high exactly once"
            )
        return value
