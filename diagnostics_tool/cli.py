
import argparse
import json
from pathlib import Path

from diagnostics_tool.diagnostics import run_diagnostics


def create_text_report(report):
    lines = [
        "PACKAGED CLI DIAGNOSTICS REPORT",
        "=" * 40,
        f"Computer: {report['computer']}",
        f"Operating System: {report['operating_system']}",
        f"Overall Status: {report['overall_status']}",
        f"Generated At: {report['generated_at']}",
        "",
        "DIAGNOSTIC RESULTS",
        "-" * 40
    ]

    for check in report["checks"]:
        lines.append(f"\n{check['name']}")
        lines.append(f"Status: {check['status']}")

        for key, value in check.items():
            if key not in ["name", "status"]:
                lines.append(f"{key}: {value}")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Packaged CLI Diagnostics Tool"
    )

    parser.add_argument(
        "--output-dir",
        default="reports",
        help="Directory for diagnostic reports"
    )

    args = parser.parse_args()

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    report = run_diagnostics()

    json_file = output_dir / "report.json"
    text_file = output_dir / "report.txt"

    with open(json_file, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    with open(text_file, "w", encoding="utf-8") as file:
        file.write(create_text_report(report))

    print("\nDIAGNOSTICS COMPLETED")
    print("=" * 35)
    print(f"Overall Status: {report['overall_status']}")
    print(f"JSON Report: {json_file}")
    print(f"Text Report: {text_file}")

    if report["overall_status"] == "error":
        return 2

    if report["overall_status"] == "warning":
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
