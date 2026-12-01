import json
from reporting.report_archive import save_report


def test_saves_json_and_markdown(tmp_path):
    md, js = save_report("commerce", {"sample": "value"}, str(tmp_path))
    assert md.exists() and js.exists()
    assert json.loads(js.read_text(encoding="utf-8"))["sample"] == "value"
