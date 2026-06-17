from pathlib import Path
import mysql.connector
import pandas as pd

# ======================
# Project paths
# ======================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

# ======================
# Find latest CSV file
# ======================

csv_files = list(DATA_DIR.glob("*.csv"))

if not csv_files:
    raise FileNotFoundError("No CSV files found in data/")

latest_file = max(
    csv_files,
    key=lambda x: x.stat().st_mtime
)

print(f"Loading file: {latest_file}")

df = pd.read_csv(latest_file)

print(f"Number of rows: {len(df)}")

# ======================
# Connect MySQL
# ======================

conn = mysql.connector.connect(
    host="host.docker.internal",  # Kết nối đến MySQL trên host
    user="root",
    password="",          # root không mật khẩu
    database="data_quality_db"
)

cursor = conn.cursor()

print("Connected to MySQL.")

# ======================
# Create table
# ======================

cursor.execute("""
CREATE TABLE IF NOT EXISTS github_repos (
    id BIGINT PRIMARY KEY,
    name VARCHAR(255),
    full_name VARCHAR(255),
    language VARCHAR(100),
    stars INT,
    forks INT,
    created_at DATETIME
)
""")

# Xóa dữ liệu cũ để tránh duplicate
cursor.execute("TRUNCATE TABLE github_repos")

print("Table ready.")

# ======================
# Insert data
# ======================

insert_query = """
INSERT INTO github_repos (
    id,
    name,
    full_name,
    language,
    stars,
    forks,
    created_at
)
VALUES (%s, %s, %s, %s, %s, %s, %s)
"""

records = []

for _, row in df.iterrows():

    records.append((
        int(row["id"]),
        row["name"],
        row["full_name"],
        row["language"] if pd.notna(row["language"]) else None,
        int(row["stars"]),
        int(row["forks"]),
        row["created_at"]
    ))

cursor.executemany(insert_query, records)

conn.commit()

print(f"Inserted {cursor.rowcount} rows successfully!")

# ======================
# Verify
# ======================

cursor.execute(
    "SELECT COUNT(*) FROM github_repos"
)

count = cursor.fetchone()[0]

print(f"Total rows in MySQL: {count}")

cursor.close()
conn.close()

print("Connection closed.")