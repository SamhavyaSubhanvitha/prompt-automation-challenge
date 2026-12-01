from datetime import datetime, timezone
from pathlib import Path
import json
import re

from reporting.report_builder import as_json_text


def save_report(task_name: str, payload: dict, output_dir: str = "artifacts"):
    folder = Path(output_dir)
    folder.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    safe_name = re.sub(r"[^a-zA-Z0-9_-]", "_", task_name)
    stem = f"{safe_name}_{stamp}"
    json_path = folder / f"{stem}.json"
    markdown_path = folder / f"{stem}.md"

    json_path.write_text(as_json_text(payload), encoding="utf-8")
    markdown = payload.get("_markdown", "")
    if not markdown:
        markdown = "# CritiGuard AI Assessment\n\n" + json.dumps(payload, indent=2, ensure_ascii=False)
    markdown_path.write_text(markdown, encoding="utf-8")
    return markdown_path, json_path
