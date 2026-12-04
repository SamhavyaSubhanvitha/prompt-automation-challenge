import pytest

import run_critiguard


def test_help_argument_exits_successfully(monkeypatch):
    monkeypatch.setattr("sys.argv", ["run_critiguard.py", "--help"])

    with pytest.raises(SystemExit) as exc:
        run_critiguard.parse_args()

    assert exc.value.code == 0


def test_invalid_task_is_rejected(monkeypatch):
    monkeypatch.setattr(
        "sys.argv",
        ["run_critiguard.py", "--task", "invalid"],
    )

    with pytest.raises(SystemExit) as exc:
        run_critiguard.parse_args()

    assert exc.value.code == 2


def test_invalid_scenario_exits_before_workflow_runs(monkeypatch):
    from engine.failure_handlers import InputRejectedError

    monkeypatch.setattr(
        run_critiguard,
        "parse_args",
        lambda: type(
            "Args",
            (),
            {"task": "all", "query": "bad"},
        )(),
    )

    with pytest.raises(SystemExit) as exc:
        run_critiguard.main()

    assert exc.value.code == 2
