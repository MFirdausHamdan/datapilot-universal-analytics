# Contributing to DataPilot

Thank you for your interest in contributing.

## Development principles
1. Prefer small, reviewable changes.
2. Keep analytical calculations deterministic where possible.
3. Document assumptions, limitations and units.
4. Add tests for new behavior and bug fixes.
5. Never commit secrets or private datasets.
6. Do not describe a quality score as proof that data is true or research is scientifically correct.

## Local setup
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

## Before submitting changes
```powershell
pytest
ruff check .
```

## Pull requests
Explain the problem, the approach, how it was tested, and any known limitations. For analytical features, include the method and assumptions used.
