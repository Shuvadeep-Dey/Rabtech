
import os
import sys
import shutil
import platform
from pathlib import Path
from datetime import datetime, timezone


def check_python():
    return {
        "name": "Python Version",
        "status": "success",
        "version": platform.python_version(),
        "implementation": platform.python_implementation(),
        "executable": sys.executable
    }


def check_disk():
    disk = shutil.disk_usage(Path.home())

    free_percent = (disk.free / disk.total) * 100

    if free_percent < 10:
        status = "warning"
    else:
        status = "success"

    return {
        "name": "Disk Space",
        "status": status,
        "total_gb": round(disk.total / (1024 ** 3), 2),
        "used_gb": round(disk.used / (1024 ** 3), 2),
        "free_gb": round(disk.free / (1024 ** 3), 2),
        "free_percent": round(free_percent, 2)
    }


def check_environment():
    variables = ["PATH", "HOME", "USERPROFILE", "VIRTUAL_ENV"]

    results = {}

    for variable in variables:
        results[variable] = bool(os.environ.get(variable))

    return {
        "name": "Environment Variables",
        "status": "success",
        "configured": results
    }


def check_tools():
    tools = ["git", "python", "pytest"]

    results = {}

    for tool in tools:
        results[tool] = shutil.which(tool) is not None

    status = "success" if all(results.values()) else "warning"

    return {
        "name": "Developer Tools",
        "status": status,
        "installed": results
    }


def run_diagnostics():
    checks = []

    functions = [
        check_python,
        check_disk,
        check_environment,
        check_tools
    ]

    for function in functions:
        try:
            checks.append(function())
        except Exception as error:
            checks.append({
                "name": function.__name__,
                "status": "error",
                "message": str(error)
            })

    statuses = [check["status"] for check in checks]

    if "error" in statuses:
        overall_status = "error"
    elif "warning" in statuses:
        overall_status = "warning"
    else:
        overall_status = "success"

    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "computer": platform.node(),
        "operating_system": platform.platform(),
        "overall_status": overall_status,
        "checks": checks
    }
