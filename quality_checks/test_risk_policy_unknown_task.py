import pytest
from pydantic import BaseModel

from engine.failure_handlers import ConfigurationError
from engine.risk_policy import apply_risk_policy


class DummyResult(BaseModel):
    value: str


def test_unknown_task_is_rejected():
    with pytest.raises(ConfigurationError, match="Unknown workflow task"):
        apply_risk_policy("unknown_task", DummyResult(value="test"))
