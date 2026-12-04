import pytest

import engine.gemini_gateway as gateway
from engine.failure_handlers import ConfigurationError


class FakeRunnable:
    def __init__(self):
        self.retry_options = None
        self.fallbacks = None

    def with_retry(self, **kwargs):
        self.retry_options = kwargs
        return self

    def with_fallbacks(self, fallbacks):
        self.fallbacks = fallbacks
        return self


class FakeModel:
    def __init__(self, **kwargs):
        self.settings = kwargs
        self.structured_schema = None
        self.runnable = FakeRunnable()

    def with_structured_output(self, schema):
        self.structured_schema = schema
        return self.runnable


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
    monkeypatch.setattr(gateway, "ChatGoogleGenerativeAI", fake_gemini_client)

    result = gateway.create_gemini_chat()

    assert result == "mock-gemini-client"
    assert captured["model"] == "test-model"
    assert captured["google_api_key"] == "test-key"
    assert captured["temperature"] == 0.2
    assert captured["max_retries"] == 0
    assert captured["timeout"] == 25


def test_gateway_strips_api_key_whitespace(monkeypatch):
    captured = {}

    def fake_gemini_client(**kwargs):
        captured.update(kwargs)
        return "mock-client"

    monkeypatch.setenv("GEMINI_API_KEY", "  test-key  ")
    monkeypatch.setattr(gateway, "ChatGoogleGenerativeAI", fake_gemini_client)

    gateway.create_gemini_chat()
    assert captured["google_api_key"] == "test-key"


def test_gateway_builds_structured_retry_and_fallback(monkeypatch):
    created = []

    def fake_gemini_client(**kwargs):
        model = FakeModel(**kwargs)
        created.append(model)
        return model

    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    monkeypatch.setenv("GEMINI_MODEL", "primary-model")
    monkeypatch.setenv("GEMINI_FALLBACK_MODEL", "fallback-model")
    monkeypatch.setattr(gateway, "ChatGoogleGenerativeAI", fake_gemini_client)

    class ExampleSchema:
        pass

    result = gateway.create_gemini_chat(ExampleSchema)

    assert len(created) == 2
    assert created[0].settings["model"] == "primary-model"
    assert created[1].settings["model"] == "fallback-model"
    assert created[0].structured_schema is ExampleSchema
    assert created[1].structured_schema is ExampleSchema
    assert result.retry_options["stop_after_attempt"] == 2
    assert result.fallbacks == [created[1].runnable]


def test_gateway_skips_duplicate_fallback(monkeypatch):
    created = []

    def fake_gemini_client(**kwargs):
        model = FakeModel(**kwargs)
        created.append(model)
        return model

    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    monkeypatch.setenv("GEMINI_MODEL", "same-model")
    monkeypatch.setenv("GEMINI_FALLBACK_MODEL", "same-model")
    monkeypatch.setattr(gateway, "ChatGoogleGenerativeAI", fake_gemini_client)

    result = gateway.create_gemini_chat(dict)
    assert len(created) == 1
    assert result.fallbacks is None
