import json

import pytest

from reporting.report_archive import save_report


def test_save_report_creates_json_and_markdown_files(tmp_path):
    payload = {
        "assessment": "Commerce",
        "_markdown": "# Commerce Assessment\n\nTest report.",
    }

    markdown_path, json_path = save_report(
        "commerce", payload, str(tmp_path)
    )

    assert markdown_path.exists()
    assert json_path.exists()
    assert markdown_path.read_text(encoding="utf-8") == payload["_markdown"]
    assert json.loads(json_path.read_text(encoding="utf-8")) == payload


def test_save_report_sanitizes_task_name(tmp_path):
    markdown_path, json_path = save_report(
        "clinical/task", {"_markdown": "Clinical report"},
        str(tmp_path),
    )

    assert "/" not in markdown_path.name
    assert "/" not in json_path.name
    assert markdown_path.name.startswith("clinical_task_")


def test_save_report_generates_markdown_when_missing(tmp_path):
    payload = {"assessment": "Quantum"}

    markdown_path, json_path = save_report(
        "quantum", payload, str(tmp_path)
    )

    markdown = markdown_path.read_text(encoding="utf-8")

    assert "# CritiGuard AI Assessment" in markdown
    assert "Quantum" in markdown
    assert json_path.exists()


def test_save_report_propagates_file_write_errors(tmp_path, monkeypatch):
    from pathlib import Path

    def fail_write(self, data, encoding=None, errors=None, newline=None):
        raise OSError("Simulated disk error")

    monkeypatch.setattr(Path, "write_text", fail_write)

    with pytest.raises(OSError, match="Simulated disk error"):
        save_report("commerce", {"_markdown": "Report"}, str(tmp_path))
