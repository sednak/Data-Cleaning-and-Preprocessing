"""
Data Cleaning and Preprocessing
Run: python clean_data.py
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
INPUT_FILE = ROOT / "data" / "raw_data.csv"
OUTPUT_DIR = ROOT / "output"
OUTPUT_FILE = OUTPUT_DIR / "cleaned_data.csv"
REPORT_FILE = OUTPUT_DIR / "cleaning_report.txt"

def clean_dataset(df: pd.DataFrame):
    """Clean a copy of the input DataFrame and return it with a report."""
    original_rows = len(df)
    work = df.copy()
    report = []

    # Normalize column names and text whitespace
    work.columns = [str(col).strip().lower().replace(" ", "_") for col in work.columns]
    for col in work.select_dtypes(include=["object", "string"]).columns:
        work[col] = work[col].astype("string").str.strip()
        work[col] = work[col].replace("", pd.NA)

    # Remove exact duplicate rows
    before = len(work)
    work = work.drop_duplicates()
    report.append(f"Duplicate rows removed: {before - len(work)}")

    # Convert known numeric columns safely
    for col in ["age", "marks"]:
        if col in work.columns:
            work[col] = pd.to_numeric(work[col], errors="coerce")

    # Impute numeric missing values with the median
    for col in work.select_dtypes(include="number").columns:
        missing = int(work[col].isna().sum())
        if missing:
            median = work[col].median()
            if pd.notna(median):
                work[col] = work[col].fillna(median)
                report.append(f"{col}: filled {missing} missing value(s) with median ({median:g})")

    # Fill missing text values with an explicit label
    for col in work.select_dtypes(include=["object", "string"]).columns:
        missing = int(work[col].isna().sum())
        if missing:
            work[col] = work[col].fillna("Unknown")
            report.append(f"{col}: filled {missing} missing value(s) with 'Unknown'")

    # Standardize city capitalization
    if "city" in work.columns:
        work["city"] = work["city"].astype("string").str.title()

    # Parse dates into ISO format; unparseable/missing dates remain blank
    if "date" in work.columns:
        parsed = pd.to_datetime(work["date"], errors="coerce", format="mixed", dayfirst=True)
        work["date"] = parsed.dt.strftime("%Y-%m-%d").fillna("")

    report.insert(0, f"Original rows: {original_rows}")
    report.insert(1, f"Final rows: {len(work)}")
    report.append(f"Missing values remaining: {int(work.isna().sum().sum())}")
    return work, report

def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Input dataset not found: {INPUT_FILE}")
    OUTPUT_DIR.mkdir(exist_ok=True)
    raw_df = pd.read_csv(INPUT_FILE)
    cleaned_df, report = clean_dataset(raw_df)
    cleaned_df.to_csv(OUTPUT_FILE, index=False)
    REPORT_FILE.write_text("\n".join(report), encoding="utf-8")
    print(cleaned_df.to_string(index=False))
    print(f"\nSaved cleaned dataset to: {OUTPUT_FILE}")
    print(f"Saved cleaning report to: {REPORT_FILE}")

if __name__ == "__main__":
    main()
