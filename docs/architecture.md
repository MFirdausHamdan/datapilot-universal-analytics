# DataPilot architecture — Phase 1

## Architectural style
DataPilot starts as a modular monolith: one deployable application with explicit internal boundaries. This keeps local development straightforward while allowing modules to be separated later if operational needs justify it.

## Layers
1. Presentation: Streamlit web interface.
2. Application: project/workflow orchestration (future).
3. Domain capabilities: connectors, profiling, quality, preparation, analytics, validation and reporting (future).
4. Infrastructure: databases, file storage, logging and deployment configuration.

## Data flow (target)
Data source -> connector -> controlled ingestion -> canonical tabular/data representation -> profiling -> quality rules -> user-approved preparation -> analysis -> validation -> visualization/report.

Not every source is naturally tabular. Nested documents, event streams and graph-shaped data may require source-specific transformations. DataPilot must preserve source metadata and document any flattening or aggregation.

## Storage separation
- Application metadata: SQLite for initial local mode; PostgreSQL is a planned deployment option.
- User datasets: separate local or managed object storage, with explicit retention and access controls.
- Credentials: environment variables or a secrets manager; never stored in source code.
- Analytical artifacts: versioned metadata, transformation logs and report outputs.

## Phase 1 implementation
The current code provides the Streamlit shell, configuration, logging, package metadata and smoke tests. It does not yet implement database connectors or analytical functionality.
