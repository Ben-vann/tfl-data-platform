TfL Data Platform

A small end-to-end data engineering project that collects London Underground line status data from the Transport for London (TfL) API, transforms it into a structured format, and incrementally loads it into PostgreSQL.

The project is designed as a simple example of an automated extract → transform → load (ETL) pipeline.

Architecture
TfL API
   │
   ▼
Extract
   │
   ▼
Raw JSON
   │
   ▼
Transform
   │
   ▼
Processed CSV
   │
   ▼
Incremental Load
   │
   ▼
PostgreSQL
Project structure
tfl-data-platform/
│
├── data/
│   ├── raw/                 # Raw API responses (not tracked by Git)
│   └── processed/           # Transformed data (not tracked by Git)
│
├── notebooks/
│   └── explore_line_status.ipynb
│
├── src/
│   ├── extract_line_status.py
│   ├── transform_line_status.py
│   └── load_line_status.py
│
├── .gitignore
├── run_pipeline.py
└── README.md


Pipeline
1. Extract

extract_line_status.py calls the TfL API and saves the response as a timestamped JSON file in data/raw/.

Each extraction captures the status of the London Underground lines at a particular point in time.

2. Transform

transform_line_status.py reads the latest raw API response and converts it into a structured dataset containing:

captured_at — timestamp of the API extraction
line_id — TfL line identifier
line_name — Underground line name
status_code — TfL status severity code
status_description — human-readable status
reason — explanation of any disruption

The transformation is incremental: it checks the existing processed dataset and only processes newer API extractions.

3. Load

load_line_status.py loads the processed data into PostgreSQL.

Before inserting data, the script checks the existing database observations using the combination of:

captured_at + line_id

This prevents the same line observation from being loaded more than once if the pipeline is run repeatedly.

4. Run the pipeline

The complete pipeline can be run with:

python run_pipeline.py

This executes the extraction, transformation and loading steps in sequence.

The pipeline is designed so that it can be run repeatedly as new TfL observations become available.

Database

The processed observations are stored in a PostgreSQL table called line_status.

Each row represents the status of one Underground line at one point in time.

For example:

captured_at	line_name	status_description
2026-08-10 12:15	Bakerloo	Minor Delays
2026-08-10 12:15	Circle	    Good Service
2026-08-10 12:45	Bakerloo	Minor Delays
2026-08-10 12:45	Northern	Minor Delays

This structure allows the data to be used for historical analysis.


This project was carried out to learn and practice several core data engineering practices:

automated API data extraction
Data transformation
Incremental processing
Incremental database loading
Relational database storage
Python virtual environments
Environment variables for database credentials
Pipeline orchestration
Git version control


