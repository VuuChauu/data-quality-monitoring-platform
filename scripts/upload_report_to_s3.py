from pathlib import Path
import boto3

BASE_DIR = Path(__file__).resolve().parent.parent
REPORT_DIR = BASE_DIR / "reports"

report_file = REPORT_DIR / "report.json"

if not report_file.exists():
    raise FileNotFoundError("report.json not found")


BUCKET_NAME = "de-data-quality-bucket-truongvu"

s3 = boto3.client("s3")

key = f"reports/{report_file.name}"

s3.upload_file(
    str(report_file),
    BUCKET_NAME,
    key
)

print(
    f"Uploaded {report_file.name} "
    f"to s3://{BUCKET_NAME}/{key}"
)