import logging
from abc import ABC, abstractmethod

from langchain_core.runnables import Runnable

from engine.failure_handlers import CritiGuardError, LLMExecutionError
from engine.risk_policy import apply_risk_policy

logger = logging.getLogger(__name__)


def _friendly_api_error(exc: Exception) -> str | None:
    """Convert known temporary Gemini failures into safe messages."""
    error_text = str(exc).lower()

    if "503" in error_text or "unavailable" in error_text:
        return (
            "Gemini is temporarily experiencing high demand (HTTP 503). "
            "Wait a minute or two and try again."
        )

    if "429" in error_text or "resource_exhausted" in error_text:
        return (
            "Gemini API rate limit or quota reached (HTTP 429). "
            "Wait before retrying or check your API quota."
        )

    if "504" in error_text or "deadline exceeded" in error_text:
        return (
            "Gemini took too long to respond (HTTP 504). "
            "Please try again shortly."
        )

    if "timeout" in error_text:
        return (
            "The Gemini request timed out. "
            "Check your connection and try again."
        )

    return None


class WorkflowManager(ABC):
    task_key: str
    output_model: type

    def __init__(self, chain: Runnable | None = None):
        self.chain = chain

    @abstractmethod
    def build_chain(self) -> Runnable:
        """Construct a LangChain Expression Language pipeline."""

    def run(self, query: str):
        try:
            # Build the chain inside the protected block so setup errors
            # receive consistent handling.
            chain = self.chain or self.build_chain()

            result = chain.invoke({"scenario": query})

            if not isinstance(result, self.output_model):
                result = self.output_model.model_validate(result)

            payload = result.model_dump()
            payload["policy"] = apply_risk_policy(self.task_key, result)

            return payload

        except CritiGuardError:
            # Preserve expected application errors and their safe messages.
            raise

        except Exception as exc:
            friendly_message = _friendly_api_error(exc)

            if friendly_message:
                logger.warning(
                    "Workflow '%s' failed due to a temporary service issue.",
                    self.task_key,
                )
                raise LLMExecutionError(
                    f"{self.task_key.title()} assessment failed: "
                    f"{friendly_message}"
                ) from exc

            # Avoid logging raw exception details, which may contain
            # request information or sensitive data.
            logger.error(
                "Workflow '%s' failed. Exception type: %s",
                self.task_key,
                type(exc).__name__,
            )

            raise LLMExecutionError(
                f"The {self.task_key} assessment could not be completed "
                "because of an unexpected error. Please try again."
            ) from exc

    @abstractmethod
    def to_markdown(self, result: dict) -> str:
        """Render a workflow result as readable Markdown."""
