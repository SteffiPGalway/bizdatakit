# BizDataKit

**Business Data Transformation & Integration Testing Toolkit**

*Transform. Generate. Validate.*

BizDataKit is a lightweight, configuration-driven Python toolkit designed for business data transformation, data migration, structured document generation and reproducible integration testing.

## Motivation

Business data often needs to be transferred between systems with different data structures, formats and validation requirements.

BizDataKit aims to simplify these workflows by providing reusable components for reading, normalizing, transforming, generating and validating business data.

## Target Audience

- Data Engineers
- Integration Engineers
- Software Engineers
- QA and Test Engineers
- ERP and System Integration Consultants

## Use Cases

- Migrating historical business data from Excel and CSV files
- Transforming tabular data into hierarchical business documents
- Generating XML and JSON messages for system integration
- Creating realistic and reproducible synthetic business data
- Validating business documents against defined schemas
- Supporting automated integration testing

## Project Status

BizDataKit is currently in early development.

The initial project foundation, package configuration and automated smoke tests are implemented.

Business data processing capabilities are under development.

## Roadmap

- [ ] Milestone 1 – Excel/CSV Import & Data Normalization
- [ ] Milestone 2 – Declarative Mapping & Grouping
- [ ] Milestone 3 – XML & JSON Generation
- [ ] Milestone 4 – Validation & Dry Run
- [ ] Milestone 5 – CLI, Python API & PyPI Release
- [ ] Milestone 6 – Synthetic Business Data Generation
- [ ] Milestone 7 – Scenario-based Integration Testing
- [ ] Milestone 8 – XML Input & Bidirectional Mapping

## Development Setup

Requirements:

- Python 3.12 or later
- Git

Create and activate a virtual environment:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

Install the package in editable mode with development dependencies:

```bash
python -m pip install -e ".[dev]"
```

Run tests:

```bash
python -m pytest -v
```

Run tests with coverage:

```bash
python -m pytest --cov=bizdatakit --cov-report=term-missing
```

## Design Principles

- Configuration over hard-coded business logic
- Reusable and modular components
- Format-independent data transformation
- Reproducible test data
- Explicit validation and transparent error handling
- Local processing and data privacy
- Independent of industry-specific business models

## Author

[SteffiPGalway](https://github.com/SteffiPGalway)

## License

BizDataKit is released under the MIT License.
See [LICENSE](LICENSE) for details.