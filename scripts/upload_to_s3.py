from pathlib import Path
import boto3

# ======================
# Project paths
# ======================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

csv_files = list(DATA_DIR.glob("*.csv"))

if not csv_files:
    raise FileNotFoundError("No CSV files found.")

latest_file = max(
    csv_files,
    key=lambda x: x.stat().st_mtime
)

BUCKET_NAME = "de-data-quality-bucket-truongvu"

s3 = boto3.client("s3")

key = f"raw/{latest_file.name}"

s3.upload_file(
    str(latest_file),
    BUCKET_NAME,
    key
)

print(f"Uploaded {latest_file.name} to s3://{BUCKET_NAME}/{key}")