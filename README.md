# Python ETL Data Pipeline

## Overview

This project showcases an end-to-end ETL pipeline built as part of my data engineering learning journey. It processes the Titanic dataset, performs validation and transformation, and loads the cleaned data into a SQLite database.

## Why I Built This

I built this project to strengthen my understanding of ETL pipelines, data validation, and how data flows from raw sources to structured storage using Python and SQL.

## Tech Stack

* Python
* Pandas
* SQLite
* Logging

---

## Pipeline Flow

1. Extract data from CSV file
2. Validate dataset (row count, missing values)
3. Transform data (cleaning + feature engineering)
4. Load data into SQLite database
5. Perform SQL-based validation and analysis

---

## Project Structure

scripts/
extract.py
transform.py
load.py
main.py
data/
output/


---

## How to Run

```bash
python main.py
```

---

## Features

* Modular ETL design (separate extract, transform, load stages)
* Logging for monitoring pipeline execution
* Data validation checks for data quality
* SQL-based analysis for post-load verification

---

## Sample Output

* Cleaned dataset successfully loaded into SQLite database
* Log file capturing ETL execution steps and status
* Survival count analysis performed using SQL queries

---

## Key Learnings

* Built end-to-end ETL pipeline
* Applied data validation techniques
* Integrated Python with SQL database
* Implemented logging for production-like pipelines

---

## Future Improvements

* Integrate with MySQL/PostgreSQL
* Schedule pipeline using cron/Airflow
* Add data visualization dashboard