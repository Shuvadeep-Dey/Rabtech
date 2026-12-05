import json
from pathlib import Path
from collections import Counter


def analyze_events(file_path=None):
    if file_path is None:
        file_path = Path(__file__).resolve().parent.parent / "diagnostic-events.json"

    with open(file_path, "r", encoding="utf-8") as file:
        data=json.load(file)

    events = data.get("events", [])

    total_events = len(events)
    levels = Counter()
    services = Counter()
    status_codes = Counter()

    valid_latencies = []
    errors = []

    for event in events:
        levels[event.get("level", "UNKNOWN")] += 1
        services[event.get("service", "UNKNOWN")] += 1
        status_codes[str(event.get("status_code", "UNKNOWN"))] += 1

        latency = event.get("latency_ms")

        if isinstance(latency, (int, float)) and not isinstance(latency, bool):
            valid_latencies.append(latency)

        if event.get("level") == "ERROR":
            errors.append(event)

    average_latency = (
        round(sum(valid_latencies) / len(valid_latencies), 2)
        if valid_latencies else None
    )

    return {
        "generated_for": data.get("generated_for"),
        "total_events": total_events,
        "log_levels": dict(levels),
        "services": dict(services),
        "status_codes": dict(status_codes),
        "average_latency_ms": average_latency,
        "missing_latency_count": total_events - len(valid_latencies),
        "error_events": errors
    }


def save_event_report(report, output_dir="reports"):
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    report_file = output_path / "event_report.json"

    with open(report_file, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    return report_file
    