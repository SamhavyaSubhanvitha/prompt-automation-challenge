import os
import time

import pytest
from dotenv import load_dotenv
from pydantic import BaseModel, ConfigDict

from engine.gemini_gateway import create_gemini_chat


class GeminiSmokeResult(BaseModel):
    model_config = ConfigDict(extra="forbid")

    status: str
    message: str


@pytest.mark.integration
def test_live_gemini_structured_response():
    load_dotenv()

    if os.getenv("RUN_GEMINI_INTEGRATION") != "1":
        pytest.skip(
            "Set RUN_GEMINI_INTEGRATION=1 to enable the live Gemini test."
        )

    api_key = os.getenv("GEMINI_API_KEY", "").strip()

    if not api_key or api_key.lower().startswith("replace_"):
        pytest.skip("A valid Gemini API key is not configured.")

    started = time.monotonic()

    model = create_gemini_chat(GeminiSmokeResult)

    result = model.invoke(
        "Return a structured response with status set to 'ok' "
        "and a short message saying Gemini integration works. "
        "Do not include any additional fields."
    )

    elapsed = time.monotonic() - started

    assert isinstance(result, GeminiSmokeResult)
    assert result.status.strip().lower() == "ok"
    assert result.message.strip()
    assert elapsed > 0

    print(f"Gemini integration completed in {elapsed:.2f} seconds.")
