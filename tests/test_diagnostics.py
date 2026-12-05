
from diagnostics_tool.diagnostics import (
    check_python,
    check_disk,
    check_environment,
    check_tools,
    run_diagnostics
)


def test_python_check():
    result = check_python()

    assert result["name"] == "Python Version"
    assert result["status"] == "success"
    assert result["version"]


def test_disk_check():
    result = check_disk()

    assert result["name"] == "Disk Space"
    assert result["total_gb"] > 0
    assert result["free_gb"] >= 0


def test_environment_check():
    result = check_environment()

    assert result["name"] == "Environment Variables"
    assert "PATH" in result["configured"]


def test_tools_check():
    result = check_tools()

    assert result["name"] == "Developer Tools"
    assert "git" in result["installed"]


def test_full_diagnostics():
    result = run_diagnostics()

    assert "overall_status" in result
    assert len(result["checks"]) == 4
from diagnostics_tool.event_analyzer import analyze_events


def test_event_analysis():
    result = analyze_events("diagnostic-events.json")

    assert result["total_events"] == 5
    assert result["log_levels"]["INFO"] == 2
    assert result["log_levels"]["WARN"] == 1
    assert result["log_levels"]["ERROR"] == 2
    assert result["missing_latency_count"] == 1
    assert result["average_latency_ms"] == 620.75
