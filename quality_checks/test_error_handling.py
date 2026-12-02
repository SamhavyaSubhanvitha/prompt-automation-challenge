
import logging

import pytest
from langchain_core.runnables import RunnableLambda

from engine.failure_handlers import LLMExecutionError
from workflows.commerce_flow import CommerceWorkflow


def test_unexpected_error_does_not_expose_sensitive_details(caplog):
    secret_detail = "SENSITIVE_TEST_TOKEN_12345"

    def failing_chain(_):
        raise RuntimeError(f"Request failed with key {secret_detail}")

    workflow = CommerceWorkflow(
        chain=RunnableLambda(failing_chain)
    )

    with caplog.at_level(logging.ERROR):
        with pytest.raises(LLMExecutionError) as error:
            workflow.run("Review ecommerce operations.")

    assert secret_detail not in str(error.value)
    assert secret_detail not in caplog.text
    assert "unexpected error" in str(error.value).lower()


def test_gemini_503_error_has_friendly_message():
    def failing_chain(_):
        raise RuntimeError("HTTP 503 service unavailable")

    workflow = CommerceWorkflow(
        chain=RunnableLambda(failing_chain)
    )

    with pytest.raises(LLMExecutionError) as error:
        workflow.run("Review ecommerce operations.")

    assert "high demand" in str(error.value).lower()
    assert "503" in str(error.value)


def test_gemini_429_error_has_friendly_message():
    def failing_chain(_):
        raise RuntimeError("429 RESOURCE_EXHAUSTED")

    workflow = CommerceWorkflow(
        chain=RunnableLambda(failing_chain)
    )

    with pytest.raises(LLMExecutionError) as error:
        workflow.run("Review ecommerce operations.")

    assert "quota" in str(error.value).lower()
    assert "429" in str(error.value)
