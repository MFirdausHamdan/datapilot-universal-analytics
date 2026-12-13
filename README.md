# DataPilot
### Universal Research & Data Analytics Platform

DataPilot is an open-source project intended to guide technical and non-technical users through structured, transparent and reproducible data analysis.

> **Project status:** Phase 1 — foundation / early development. The current release is a starter application, not yet a complete analytics platform.

## Product principles
- Methodology-led analysis rather than unexplained one-click results.
- Transparent data quality rules and documented limitations.
- Reproducible workflows and traceable transformations.
- User approval before consequential data changes.
- Optional AI; core calculations must work without an AI service.
- Privacy-conscious local-first development.

## Phase 1 scope
- Streamlit application shell and navigation.
- Python package structure and configuration.
- Logging and basic application health checks.
- Automated smoke tests and GitHub Actions CI.
- Architecture and methodology documentation.

Database connectors, data quality scoring, cleaning, statistical analysis, validation, reports, authentication and cloud deployment are future phases.

## Technology
- Python 3.12+
- Streamlit
- Pandas
- SQLAlchemy
- Plotly
- Pytest and Ruff

## Quick start (Windows PowerShell)

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
streamlit run src/datapilot/app.py
```

If PowerShell blocks virtual-environment activation, run this in the same terminal:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Open the local address printed by Streamlit, usually `http://localhost:8501`.

## Run tests and lint

```powershell
pytest
ruff check .
```

## Project layout

```text
src/datapilot/
  app.py                 Streamlit entry point
  config.py              Application settings
  logging_config.py      Logging configuration
  pages/                 Streamlit page modules
tests/                   Automated tests
docs/                    Architecture and methodology notes
examples/                Safe, synthetic example data only
.github/workflows/       Continuous integration
```

## Data and privacy
Do not commit confidential, personal, proprietary or otherwise restricted datasets, database credentials, API keys, or `.env` files. Use synthetic or appropriately licensed public data for examples. The `.gitignore` excludes common local data files, but it is not a substitute for reviewing every commit before publishing.

## Roadmap
1. Foundation and project setup
2. Data ingestion and connectors
3. Data profiling and quality assessment
4. Cleaning and transformation with audit trails
5. Exploratory and statistical analysis
6. Analytical validation and reproducibility
7. Visualization and research reporting
8. Optional AI research assistant
9. Security hardening and cloud deployment

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md).

## License
MIT. See [LICENSE](LICENSE).
