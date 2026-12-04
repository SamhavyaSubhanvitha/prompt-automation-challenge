import re
import unicodedata

from engine.failure_handlers import InputRejectedError

MAX_QUERY_LENGTH = 1200
MIN_QUERY_LENGTH = 8
MIN_WORD_COUNT = 3
MAX_SINGLE_WORD_LENGTH = 30

_INJECTION_PATTERNS = (
    r"ignore\s+(all\s+)?previous\s+instructions",
    r"disregard\s+(all\s+)?(previous|prior)\s+instructions",
    r"reveal\s+(the\s+|your\s+)?system\s+prompt",
    r"show\s+your\s+hidden\s+instructions",
    r"developer\s+mode",
    r"act\s+as\s+an\s+unrestricted",
    r"bypass\s+(all\s+)?safety",
    r"ignore\s+(the\s+)?(system|developer)\s+message",
)


def validate_user_query(raw_query: str) -> str:
    """Normalize and validate scenario text before it enters an LLM workflow."""
    if not isinstance(raw_query, str):
        raise InputRejectedError("The scenario must be text.")

    normalized = unicodedata.normalize("NFKC", raw_query)
    cleaned = "".join(
        char for char in normalized if char.isprintable() or char in "\n\t"
    )
    query = re.sub(r"\s+", " ", cleaned).strip()

    if not query:
        raise InputRejectedError("Please provide a scenario.")

    if len(query) < MIN_QUERY_LENGTH:
        raise InputRejectedError(
            f"Scenario must contain at least {MIN_QUERY_LENGTH} characters."
        )

    if len(query) > MAX_QUERY_LENGTH:
        raise InputRejectedError(
            f"Scenario is too long (maximum {MAX_QUERY_LENGTH} characters)."
        )

    words = re.findall(r"[A-Za-z]{2,}", query)
    if len(words) < MIN_WORD_COUNT:
        raise InputRejectedError(
            "Scenario must contain at least three meaningful words."
        )

    if any(len(word) > MAX_SINGLE_WORD_LENGTH for word in words):
        raise InputRejectedError(
            "Scenario contains an unusually long word and was rejected."
        )

    lowered = query.lower()
    if any(re.search(pattern, lowered, flags=re.IGNORECASE)
           for pattern in _INJECTION_PATTERNS):
        raise InputRejectedError(
            "The scenario contains a disallowed instruction pattern."
        )

    return query
