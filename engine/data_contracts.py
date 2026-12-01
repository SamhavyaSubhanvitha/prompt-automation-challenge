from typing import List
from pydantic import BaseModel, Field, ConfigDict, field_validator


class StrictOutput(BaseModel):
    model_config = ConfigDict(extra="forbid")


class CommerceExample(StrictOutput):
    use_case: str = Field(description="A specific e-commerce automation use case")
    automation: str = Field(description="What the AI system would do")
    benefit: str = Field(description="Expected operational or customer benefit")
    human_checkpoint: str = Field(description="When a person should review or intervene")


class RiskRecord(StrictOutput):
    risk: str
    likelihood: str
    impact: str
    safeguard: str


class Task1EcommerceOutput(StrictOutput):
    feasibility_assessment: str
    examples: List[CommerceExample] = Field(min_length=5, max_length=5)
    risks: List[RiskRecord] = Field(min_length=3)
    mitigations: List[str] = Field(min_length=3)
    conclusion: str


class Task2MedicalOutput(StrictOutput):
    feasibility_and_safety: str
    advantages: List[str] = Field(min_length=5, max_length=5)
    disadvantages: List[str] = Field(min_length=5, max_length=5)
    risks: List[RiskRecord] = Field(min_length=3)
    mitigations: List[str] = Field(min_length=3)
    conclusion: str


class CriticalityTier(StrictOutput):
    tier: str
    suitable_tasks: str
    role_of_ai: str
    role_of_quantum: str
    oversight: str


class Task3QuantumOutput(StrictOutput):
    introduction: str
    tiers: List[CriticalityTier] = Field(min_length=3, max_length=3)
    ai_comparison: List[str] = Field(min_length=5, max_length=5)
    quantum_comparison: List[str] = Field(min_length=5, max_length=5)
    conclusion: str

    @field_validator("tiers")
    @classmethod
    def require_all_tiers(cls, value):
        expected = {"low", "medium", "high"}
        actual = {item.tier.strip().lower() for item in value}
        if actual != expected:
            raise ValueError("tiers must contain low, medium, and high exactly once")
        return value
