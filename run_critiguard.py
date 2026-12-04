import argparse
import logging

from dotenv import load_dotenv

from engine.failure_handlers import CritiGuardError
from engine.input_guard import validate_user_query
from reporting.report_archive import save_report
from workflows.commerce_flow import CommerceWorkflow
from workflows.clinical_flow import ClinicalWorkflow
from workflows.quantum_analysis_flow import QuantumAnalysisWorkflow


TASKS = {
    "commerce": CommerceWorkflow,
    "clinical": ClinicalWorkflow,
    "quantum": QuantumAnalysisWorkflow,
}


def parse_args():
    parser = argparse.ArgumentParser(
        description="CritiGuard AI - automation feasibility and risk assessment"
    )
    parser.add_argument(
        "--task",
        choices=["commerce", "clinical", "quantum", "all"],
        default="all",
        help="Which assessment to run",
    )
    parser.add_argument(
        "--query",
        default="Assess practical automation opportunities, limitations and safeguards.",
        help="Short scenario/context for the assessment",
    )
    return parser.parse_args()


def main():
    load_dotenv()
    args = parse_args()

    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s | %(name)s | %(message)s",
    )

    try:
        query = validate_user_query(args.query)
    except CritiGuardError as exc:
        logging.error("%s", exc)
        raise SystemExit(2) from exc

    selected = (
        list(TASKS.items())
        if args.task == "all"
        else [(args.task, TASKS[args.task])]
    )

    succeeded = []
    failed = []

    try:
        for task_name, workflow_type in selected:
            print(
                f"\n{'=' * 72}\n"
                f"CRITIGUARD AI | {task_name.upper()} ASSESSMENT\n"
                f"{'=' * 72}"
            )

            try:
                workflow = workflow_type()
                result = workflow.run(query)
                result["_markdown"] = workflow.to_markdown(result)

                markdown_path, json_path = save_report(task_name, result)

                print(result["_markdown"])
                print(f"\nSaved: {markdown_path}")
                print(f"Saved: {json_path}")

                succeeded.append(task_name)

            except (CritiGuardError, OSError) as exc:
                logging.error(
                    "%s assessment failed: %s",
                    task_name.title(),
                    exc,
                )
                failed.append(task_name)
                continue

        print("\n" + "=" * 72)
        print("CRITIGUARD AI | RUN SUMMARY")
        print("=" * 72)
        print(f"Successful assessments: {len(succeeded)}")
        print(f"Failed assessments: {len(failed)}")

        if succeeded:
            print("Completed: " + ", ".join(succeeded))

        if failed:
            print("Failed: " + ", ".join(failed))
            raise SystemExit(2)

        print("All requested assessments completed successfully.")

    except KeyboardInterrupt:
        print("\nStopped by user.")
        raise SystemExit(130)


if __name__ == "__main__":
    main()
