# Smart Farming Data Engineering & Machine Learning

[![Python tests](https://github.com/Cxrlo19/smart-farming-data-platform/actions/workflows/tests.yml/badge.svg?branch=master)](https://github.com/Cxrlo19/smart-farming-data-platform/actions/workflows/tests.yml)

## Overview

An end-to-end agricultural data engineering and machine learning project
that processes agricultural observations, automates ETL workflows,
classifies crop types, and provides interactive analytical reports.

## Technology Stack

- Python & Pandas
- PostgreSQL
- Apache Airflow
- Docker
- Scikit-learn
- Power BI
- Pytest

## Architecture

```mermaid
flowchart TD
    A[Raw CSV] --> B[Ingestion]
    B --> C[Validation]
    C --> D[Transformation]
    D --> E[Processed CSV]
    E --> F[PostgreSQL]
    F --> G[Post-load verification]
    G --> H[Machine Learning]
    G --> I[Power BI]
```

Apache Airflow orchestrates the ETL workflow, while Docker provides
the containerized infrastructure.

## Dataset

[Smart Farming Data 2024](https://www.kaggle.com/datasets/datasetengineer/smart-farming-data-2024-sf24)

The CSV used in this project contains:
- 2,200 observations
- 23 original columns, including the target
- 22 crop classes
- 100 observations per class

The actual CSV dimensions differ from the dataset description.

## Machine Learning Results

| Model | Cross-validation Accuracy |
|---|---:|
| Random Forest | 99.43% |
| Logistic Regression | 96.76% |
| KNN | 96.59% |

The selected Random Forest model achieved 99.55% test accuracy
using seven agricultural features.

These are exploratory, within-dataset results. Real-world
generalization has not been independently validated.

## Features

- Modular ETL pipeline
- Automated data quality validation
- PostgreSQL database storage
- Transactional full-refresh loading
- Airflow task orchestration and retries
- Automated unit tests
- Model serialization and inference
- Interactive Power BI reports

## Getting Started

For a fresh installation:

1. Copy `.env.example` to `.env` and configure the credentials.
2. Download the dataset into `data/raw/`.
3. Install dependencies.

```bash
python -m pip install -r requirements-dev.txt
```

4. Start PostgreSQL.

```bash
docker compose up -d postgres
```

5. Execute `sql/schema.sql` against the PostgreSQL database.
6. Build and start Airflow.

```bash
docker compose up -d --build airflow
```

7. Access Airflow at http://localhost:8080 and trigger
   the `smart_farming_etl` DAG.

## Testing

GitHub Actions runs the automated pytest suite on every push and on pull requests targeting `master`. The tests cover ingestion, transformation, CSV storage, and data quality validation; they do not require the Kaggle dataset or a running PostgreSQL database.

To run the same tests locally:

```bash
python -m pytest -v
```

## Power BI

The report includes two analytical pages:

- Crop Overview
- Soil & Nutrients

The report connects to PostgreSQL and supports interactive filtering.

## Author

Carl Baptiste
