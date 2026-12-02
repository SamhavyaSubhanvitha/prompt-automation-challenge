
import os

from langchain_google_genai import ChatGoogleGenerativeAI

from engine.failure_handlers import ConfigurationError


def create_gemini_chat():
    """
    Create the LangChain Gemini chat model.

    Configuration is read from environment variables:
    - GEMINI_API_KEY: required Google Gemini API key.
    - GEMINI_MODEL: Gemini model name.

    This function creates the client. The actual API request is
    performed later when a LangChain chain invokes the model.
    """
    api_key = os.getenv("GEMINI_API_KEY", "").strip()

    if not api_key:
        raise ConfigurationError(
            "GEMINI_API_KEY is missing. "
            "Copy .env.example to .env and add your key."
        )

    model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip()

    if not model_name:
        raise ConfigurationError(
            "GEMINI_MODEL cannot be empty. Set a valid Gemini model name."
        )

    return ChatGoogleGenerativeAI(
        model=model_name,
        google_api_key=api_key,
        temperature=0.2,
        max_retries=2,
        timeout=60,
    )
