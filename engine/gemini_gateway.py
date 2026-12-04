import os
import logging

from langchain_google_genai import ChatGoogleGenerativeAI

from engine.failure_handlers import ConfigurationError

logger = logging.getLogger(__name__)


def _build_model(model_name: str, api_key: str):
    """Create one Gemini client; LCEL controls retries at invocation time."""
    return ChatGoogleGenerativeAI(
        model=model_name,
        google_api_key=api_key,
        temperature=0.2,
        max_retries=0,
        timeout=60,
    )


def create_gemini_chat(output_model=None):
    """
    Create a Gemini model or a structured LCEL runnable.

    GEMINI_MODEL selects the primary model.
    GEMINI_FALLBACK_MODEL selects an optional, distinct fallback model.

    When output_model is supplied, structured-output conversion is applied
    to both models before retry/fallback composition. This ensures fallback
    responses obey the same Pydantic contract.
    """
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key or api_key in {
        "your_gemini_api_key_here",
        "replace_with_your_google_ai_studio_key",
        "paste_your_actual_key_here",
    }:
        raise ConfigurationError(
            "GEMINI_API_KEY is missing or still contains a placeholder. "
            "Add your real key to .env."
        )

    primary_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip()
    if not primary_name:
        raise ConfigurationError(
            "GEMINI_MODEL cannot be empty. Set a valid Gemini model name."
        )

    primary = _build_model(primary_name, api_key)

    # Preserve the original client-factory behavior for callers/tests that
    # explicitly request the raw model without a structured-output schema.
    if output_model is None:
        return primary

    primary_runnable = primary.with_structured_output(output_model).with_retry(
        stop_after_attempt=2,
        wait_exponential_jitter=True,
    )

    fallback_name = os.getenv(
        "GEMINI_FALLBACK_MODEL", "gemini-2.5-flash-lite"
    ).strip()

    if not fallback_name:
        return primary_runnable

    if fallback_name == primary_name:
        logger.warning(
            "GEMINI_FALLBACK_MODEL matches GEMINI_MODEL; fallback is disabled."
        )
        return primary_runnable

    fallback = _build_model(fallback_name, api_key)
    fallback_runnable = fallback.with_structured_output(output_model).with_retry(
        stop_after_attempt=2,
        wait_exponential_jitter=True,
    )

    return primary_runnable.with_fallbacks([fallback_runnable])
