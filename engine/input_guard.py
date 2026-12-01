import re

from engine.failure_handlers import InputRejectedError

MAX_QUERY_LENGTH = 1200
MIN_QUERY_LENGTH = 8

_INJECTION_PATTERNS = (
    r"ignore\s+(all\s+)?previous\s+instructions",
    r"reveal\s+(the\s+)?system prompt",
    r"show\s+your\s+hidden instructions",
    r"act\s+as\s+an\s+unrestricted",
    r"bypass\s+(all\s+)?safety",
)


def validate_user_query(raw_query: str) -> str:
    if not isinstance(raw_query, str):
        raise InputRejectedError("The scenario must be text.")
    query = raw_query.strip()
    if not query:
        raise InputRejectedError("Please provide a scenario.")
    if len(query) < MIN_QUERY_LENGTH:
        raise InputRejectedError(f"Scenario must contain at least {MIN_QUERY_LENGTH} characters.")
    if len(query) > MAX_QUERY_LENGTH:
        raise InputRejectedError(f"Scenario is too long (maximum {MAX_QUERY_LENGTH} characters).")
    if not re.search(r"[A-Za-z]{3,}", query):
        raise InputRejectedError("Scenario must contain meaningful words.")
    if re.fullmatch(r"[\d\W_]+", query):
        raise InputRejectedError("A numeric-only scenario is not accepted.")
    lowered = query.lower()
    if any(re.search(pattern, lowered) for pattern in _INJECTION_PATTERNS):
        raise InputRejectedError("The scenario contains a disallowed instruction pattern.")
    return query
