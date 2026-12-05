
# Packaged CLI Diagnostics Tool

## Overview

This is a Python command-line application that checks
the computer's development environment.

## Features

- Python version detection
- Disk space monitoring
- Environment variable inspection
- Developer tool detection
- JSON report generation
- Human-readable text report
- Automated testing

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Open the project directory:

```bash
cd Packaged-CLI-Diagnostics-Tool
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install the package:

```bash
python -m pip install -e ".[dev]"
```

## Usage

Run:

```bash
diagnostics-tool
```

Alternatively:

```bash
python -m diagnostics_tool.cli
```

To choose an output folder:

```bash
diagnostics-tool --output-dir my-reports
```

## Testing

Run:

```bash
pytest
```

## Output

The application generates:

- report.json
- report.txt

## Exit Codes

- 0: Successful diagnostics
- 1: Warning detected
- 2: Error detected
