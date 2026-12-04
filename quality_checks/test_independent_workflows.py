from engine.failure_handlers import LLMExecutionError
import run_critiguard


class FakeWorkflow:
    def __init__(self, should_fail=False):
        self.should_fail = should_fail

    def run(self, query):
        if self.should_fail:
            raise LLMExecutionError("Simulated workflow failure")
        return {"status": "success"}

    def to_markdown(self, result):
        return "Assessment completed."


def test_all_tasks_continue_after_one_workflow_fails(monkeypatch, capsys):
    class FakeCommerce:
        def __new__(cls):
            return FakeWorkflow(should_fail=True)

    class FakeClinical:
        def __new__(cls):
            return FakeWorkflow()

    class FakeQuantum:
        def __new__(cls):
            return FakeWorkflow()

    monkeypatch.setattr(
        run_critiguard,
        "TASKS",
        {
            "commerce": FakeCommerce,
            "clinical": FakeClinical,
            "quantum": FakeQuantum,
        },
    )

    monkeypatch.setattr(
        run_critiguard,
        "parse_args",
        lambda: type(
            "Args",
            (),
            {
                "task": "all",
                "query": "Assess practical automation opportunities.",
            },
        )(),
    )

    monkeypatch.setattr(
        run_critiguard,
        "save_report",
        lambda task, result: (f"{task}.md", f"{task}.json"),
    )

    try:
        run_critiguard.main()
    except SystemExit as exc:
        assert exc.code == 2
    else:
        raise AssertionError("Expected exit code 2 after a workflow failure")

    output = capsys.readouterr().out

    assert "CLINICAL ASSESSMENT" in output
    assert "QUANTUM ASSESSMENT" in output
    assert "Successful assessments: 2" in output
    assert "Failed assessments: 1" in output
