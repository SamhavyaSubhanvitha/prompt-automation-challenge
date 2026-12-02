
import pytest

import engine.gemini_gateway as gateway
from engine.failure_handlers import ConfigurationError


def test_gateway_rejects_missing_api_key(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)

    with pytest.raises(ConfigurationError, match="GEMINI_API_KEY"):
        gateway.create_gemini_chat()


def test_gateway_rejects_empty_model_name(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    monkeypatch.setenv("GEMINI_MODEL", "   ")

    with pytest.raises(ConfigurationError, match="GEMINI_MODEL"):
        gateway.create_gemini_chat()


def test_gateway_uses_configured_gemini_settings(monkeypatch):
    captured = {}

    def fake_gemini_client(**kwargs):
        captured.update(kwargs)
        return "mock-gemini-client"

    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    monkeypatch.setenv("GEMINI_MODEL", "test-model")

    monkeypatch.setattr(
        gateway,
        "ChatGoogleGenerativeAI",
        fake_gemini_client,
    )

    result = gateway.create_gemini_chat()

    assert result == "mock-gemini-client"
    assert captured["model"] == "test-model"
    assert captured["google_api_key"] == "test-key"
    assert captured["temperature"] == 0.2
    assert captured["max_retries"] == 2
    assert captured["timeout"] == 60


def test_gateway_strips_api_key_whitespace(monkeypatch):
    captured = {}

    def fake_gemini_client(**kwargs):
        captured.update(kwargs)
        return "mock-client"

    monkeypatch.setenv("GEMINI_API_KEY", "  test-key  ")
    monkeypatch.setattr(
        gateway,
        "ChatGoogleGenerativeAI",
        fake_gemini_client,
    )

    gateway.create_gemini_chat()

    assert captured["google_api_key"] == "test-key"
