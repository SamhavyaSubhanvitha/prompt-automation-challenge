import json
from pathlib import Path


def as_json_text(payload: dict) -> str:
    return json.dumps(payload, indent=2, ensure_ascii=False)


def as_markdown_text(workflow, payload: dict) -> str:
    return workflow.to_markdown(payload)
