import os
import logging

from langchain_google_genai import ChatGoogleGenerativeAI

from engine.failure_handlers import ConfigurationError

logger = logging.getLogger(__name__)


def _build_model(model_name: str, api_key: str):
    """Create a Gemini client with a bounded request timeout."""
    return ChatGoogleGenerativeAI(
        model=model_name,
        google_api_key=api_key,
        temperature=0.2,
        max_retries=0,
        timeout=25,
    )


def create_gemini_chat(output_model=None):
    """
    Create a Gemini model or structured LCEL runnable.

    The primary model gets one retry for transient failures.
    A distinct fallback model is used if the primary fails.
    """
    api_key = os.getenv("GEMINI_API_KEY", "").strip()

    placeholders = {
        "your_gemini_api_key_here",
        "replace_with_your_google_ai_studio_key",
        "paste_your_actual_key_here",
    }

    if not api_key or api_key.lower() in placeholders:
        raise ConfigurationError(
            "GEMINI_API_KEY is missing or still contains a placeholder. "
            "Add your real key to .env."
        )

    primary_name = os.getenv(
        "GEMINI_MODEL", "gemini-3.8-flash"
    ).strip()

    if not primary_name:
        raise ConfigurationError(
            "GEMINI_MODEL cannot be empty. Set a valid Gemini model name."
        )

    logger.info("Configuring Gemini primary model: %s", primary_name)
    primary = _build_model(primary_name, api_key)

    if output_model is None:
        return primary

    primary_runnable = primary.with_structured_output(
        output_model
    ).with_retry(
        stop_after_attempt=2,
        wait_exponential_jitter=True,
    )

    fallback_name = os.getenv(
        "GEMINI_FALLBACK_MODEL", "gemini-3.5-flash-lite"
    ).strip()

    if not fallback_name:
        logger.warning("No Gemini fallback model configured.")
        return primary_runnable

    if fallback_name == primary_name:
        logger.warning(
            "Fallback model matches primary model; fallback is disabled."
        )
        return primary_runnable

    logger.info("Configuring Gemini fallback model: %s", fallback_name)
    fallback = _build_model(fallback_name, api_key)

    # Keep fallback to one attempt to bound total request time.
    fallback_runnable = fallback.with_structured_output(output_model)

    return primary_runnable.with_fallbacks([fallback_runnable])
