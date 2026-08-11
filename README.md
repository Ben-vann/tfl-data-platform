# TfL Data Platform

A small end-to-end data engineering project that collects London Underground service-status data from the Transport for London (TfL) API, validates and transforms the data, and incrementally loads it into PostgreSQL for historical analysis.

The pipeline runs automatically every 15 minutes and includes data-quality checks, logging, incremental loading, and automated tests.

## Architecture

```text
                    TfL API
                       │
                       ▼
                   Extraction
                       │
                       ▼
                 Raw JSON files
                       │
                       ▼
                 Data validation
                       │
                       ▼
                  Transformation
                       │
                       ▼
               Processed dataset
                       │
                       ▼
              Incremental database load
                       │
                       ▼
                  PostgreSQL
                       │
                       ▼
                  SQL analysis
```

## Technologies

* **Python** — extraction, transformation, validation and pipeline orchestration
* **Pandas** — data transformation
* **PostgreSQL** — relational data storage
* **SQL** — querying and analysis
* **pytest** — automated testing
* **Task Scheduler** — automated pipeline execution
* **Git/GitHub** — version control
* **Environment variables** — database credential management

## Project Structure

```text
tfl-data-platform/
│
├── data/
│   ├── raw/                         # Raw API responses (not tracked)
│   └── processed/                   # Transformed data (not tracked)
│
├── notebooks/
│   └── explore_line_status.ipynb    # Initial data exploration
│
├── sql/
│   ├── 01_status_counts.sql         # Status distribution analysis
│   └── 02_disruption_rates.sql      # Disruption-rate analysis
│
├── src/
│   ├── extract_line_status.py       # API extraction
│   ├── validate_line_status.py      # Data-quality validation
│   ├── transform_line_status.py     # Data transformation
│   └── load_line_status.py          # PostgreSQL loading
│
├── tests/
│   ├── test_transform_line_status.py
│   └── test_validate_line_status.py
│
├── run_pipeline.py                  # Pipeline orchestration
├── .gitignore
└── README.md
```

## Pipeline

### 1. Extract

`extract_line_status.py` calls the TfL API and saves each response as a timestamped JSON file in `data/raw/`.

Each extraction represents a snapshot of London Underground line statuses at a particular point in time.

The raw data is retained locally so that the original API response is available for subsequent processing and inspection.

### 2. Validate

`validate_line_status.py` performs basic data-quality checks before the data is transformed.

The validation checks that:

* the expected top-level fields are present
* the expected number of Underground lines is returned
* each line contains the required fields
* line IDs are unique

If a validation check fails, the pipeline stops rather than loading potentially invalid data into the database.

### 3. Transform

`transform_line_status.py` converts the nested TfL API response into a tabular dataset containing:

| Column               | Description                                   |
| -------------------- | --------------------------------------------- |
| `captured_at`        | Timestamp when the API response was retrieved |
| `line_id`            | TfL line identifier                           |
| `line_name`          | Underground line name                         |
| `status_code`        | TfL status severity code                      |
| `status_description` | Human-readable service status                 |
| `reason`             | Explanation of a disruption, where available  |

The transformation is incremental. It checks the existing processed dataset and only adds observations from new API extractions.

### 4. Load

`load_line_status.py` loads the processed observations into PostgreSQL.

Before inserting data, the script checks existing observations using:

```text
captured_at + line_id
```

This prevents duplicate observations from being inserted if the pipeline is run repeatedly.

The resulting `line_status` table contains one observation for each Underground line at each extraction time.

### 5. Orchestration and logging

`run_pipeline.py` executes the pipeline steps in sequence:

```text
Extract
   ↓
Validate
   ↓
Transform
   ↓
Load
```

The pipeline uses Python logging to record when each stage starts and whether the pipeline completes successfully.

Errors are also recorded and cause the pipeline to stop rather than silently continuing with incomplete data.

Example:

```text
2026-08-11 10:26:56 | INFO | Starting pipeline
2026-08-11 10:26:56 | INFO | Running src/extract_line_status.py
2026-08-11 10:26:57 | INFO | Running src/validate_line_status.py
2026-08-11 10:26:57 | INFO | Running src/transform_line_status.py
2026-08-11 10:26:58 | INFO | Running src/load_line_status.py
2026-08-11 10:26:59 | INFO | Pipeline completed successfully
```

### 6. Scheduling

The pipeline is configured to run automatically every **15 minutes** using Windows Task Scheduler.

This allows the PostgreSQL database to continuously accumulate historical TfL observations without manually running the pipeline.

## Database

The processed observations are stored in a PostgreSQL table called `line_status`.

Each row represents the status of one Underground line at one point in time.

Example:

| captured_at      | line_name | status_description |
| ---------------- | --------- | ------------------ |
| 2026-08-10 12:15 | Bakerloo  | Minor Delays       |
| 2026-08-10 12:15 | Circle    | Good Service       |
| 2026-08-10 12:30 | Bakerloo  | Minor Delays       |
| 2026-08-10 12:30 | Northern  | Minor Delays       |

Because observations are retained over time, the database can be used to analyse historical service reliability rather than only displaying the current status.

## SQL Analysis

The project includes SQL queries for analysing the accumulated data.

Examples include:

* counting observations by line and service status
* calculating the proportion of observations in which each line experienced disruption

For example, historical data can be used to produce a summary such as:

| Line     | Observations | Disruptions | Disruption rate |
| -------- | -----------: | ----------: | --------------: |
| Central  |           21 |          21 |          100.0% |
| Bakerloo |           21 |          14 |           66.7% |
| Northern |           21 |           9 |           42.9% |
| Victoria |           21 |           7 |           33.3% |

These figures are illustrative snapshots of the collected data rather than claims about long-term TfL reliability.

## Testing

The project uses `pytest` for automated testing.

Tests currently cover:

* transformation of TfL API responses into the expected tabular structure
* handling of missing disruption reasons
* timestamp conversion
* validation of required API fields
* expected line counts
* duplicate line detection

Current test suite:

```text
3 passed
```

## Running the Pipeline

Create and activate the virtual environment, install the required dependencies, configure the database credentials, and run:

```powershell
python run_pipeline.py
```

To run the test suite:

```powershell
pytest
```

## Data Engineering Practices Demonstrated

This project was built to practise and demonstrate several core data engineering concepts:

* API ingestion
* raw data preservation
* data-quality validation
* structured data transformation
* incremental processing
* incremental database loading
* relational database design
* SQL analysis
* pipeline orchestration
* automated scheduling
* logging and error handling
* automated testing with pytest
* Python virtual environments
* environment-based credential management
* Git version control

## Purpose

The project was developed as a practical exercise in building a small but complete data pipeline, with an emphasis on reliability and repeatable processing rather than simply retrieving and displaying API data.
