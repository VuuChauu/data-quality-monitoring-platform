import json
from pathlib import Path

import pandas as pd

# ======================
# Define project paths
# ======================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)

# ======================
# Find newest CSV file
# ======================

csv_files = list(DATA_DIR.glob("*.csv"))

if not csv_files:
    raise FileNotFoundError("No CSV files found in data/")

latest_file = max(csv_files, key=lambda x: x.stat().st_mtime)

print(f"Validating: {latest_file}")

df = pd.read_csv(latest_file)

# ======================
# Quality Checks
# ======================

# 1. Missing values
missing_values = df.isnull().sum().to_dict()

# 2. Duplicate rows
duplicates = int(df.duplicated().sum())

# 3. Schema validation
expected_columns = [
    "id",
    "name",
    "full_name",
    "language",
    "stars",
    "forks",
    "created_at"
]

missing_columns = list(
    set(expected_columns) - set(df.columns)
)

# 4. Business rules
negative_stars = int((df["stars"] < 0).sum())
negative_forks = int((df["forks"] < 0).sum())

# Language missing percentage
language_missing_pct = round(
    (missing_values["language"] / len(df)) * 100,
    2
)

# ======================
# Final status
# ======================

status = "PASS"

if duplicates > 0:
    status = "FAIL"

if missing_columns:
    status = "FAIL"

if negative_stars > 0:
    status = "FAIL"

if negative_forks > 0:
    status = "FAIL"

# Business rule:
# FAIL nếu > 10% repo không có language
if language_missing_pct > 10:
    status = "FAIL"

# ======================
# Report
# ======================

report = {
    "file_name": latest_file.name,
    "total_rows": len(df),

    "missing_values": missing_values,

    "language_missing_pct": language_missing_pct,

    "duplicates": duplicates,

    "missing_columns": missing_columns,

    "negative_stars": negative_stars,

    "negative_forks": negative_forks,

    "validation_status": status
}

report_file = REPORT_DIR / "report.json"

with open(report_file, "w") as f:
    json.dump(report, f, indent=4)

print("\nValidation Report:")
print(json.dumps(report, indent=4))

print(f"\nSaved report: {report_file}")