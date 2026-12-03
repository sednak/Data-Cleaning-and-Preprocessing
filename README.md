# Data Cleaning and Preprocessing

## Objective
Transform a raw CSV dataset into a consistent, reliable format suitable for analysis while preserving the original source data.

## Features
- Detects and removes exact duplicate rows.
- Trims leading/trailing whitespace from text.
- Converts known numeric columns (`age`, `marks`) to numeric types.
- Handles missing numeric values using the median.
- Labels missing text values as `Unknown`.
- Standardizes city capitalization.
- Converts parseable dates to `YYYY-MM-DD`.
- Saves a cleaning report and a cleaned CSV separately.
- Keeps the original dataset unchanged in `data/raw_data.csv`.

## Project structure
```text
data-cleaning-project/
├── data/
│   └── raw_data.csv
├── output/
│   └── (generated files appear here after running)
├── clean_data.py
├── requirements.txt
└── README.md
```

## Requirements
- Python 3.9+
- pandas

## How to run
1. Download or clone this repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run:
   ```bash
   python clean_data.py
   ```
4. Find the cleaned dataset and report in the `output/` folder.

## Cleaning decisions
- **Duplicates:** exact duplicate rows are removed.
- **Missing numeric values:** median imputation is used because it is less affected by extreme values than the mean.
- **Missing text values:** replaced with `Unknown` rather than deleting the record.
- **Dates:** parsed into ISO format; values that cannot be parsed remain blank for review.
- **Integrity:** the raw CSV is never overwritten; all changes are applied to a copy.

## Validation
After running, check:
- The number of rows before and after duplicate removal.
- Whether expected columns have the correct data types.
- Whether missing values remain.
- Whether dates use the same format.
- Whether the original raw file remains unchanged.

## Note
This is a demonstration dataset. For a real dataset, review the meaning of each column before choosing an imputation method. Do not automatically remove unusual values without checking whether they are valid observations.
