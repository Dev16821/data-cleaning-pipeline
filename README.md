# Data Cleaning Pipeline for Messy Datasets

This project is a Python-based data cleaning pipeline designed to clean messy datasets from different domains such as healthcare, engineering, sales, business analytics, and more.

## Features

- Load datasets from CSV, Excel, and JSON files
- Clean column names
- Handle missing values
- Clean string/object columns
- Standardize categorical values
- Remove duplicate rows
- Handle numerical outliers using the IQR method
- Round floating-point values
- Save cleaned datasets as CSV files

## Project Structure

```text
task 1/
├── data/
│   ├── raw_data/
│   │   ├── healthcare_messy_dataset.csv
│   │   └── engineering_messy_dataset.csv
│   └── cleaned_data/
│       ├── cleaned_healthcare_messy_dataset.csv
│       └── cleaned_engineering_messy_dataset.csv
├── src/
│   ├── analyser.py
│   ├── cleaner.py
│   ├── loader.py
│   ├── memory_cleaner.py
│   ├── outlier_handler.py
│   └── pipeline.py
├── main.py
├── .gitignore
└── README.md
