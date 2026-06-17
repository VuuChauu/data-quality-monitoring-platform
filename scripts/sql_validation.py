from pathlib import Path
import mysql.connector
import json

# ======================
# Connect MySQL
# ======================

conn = mysql.connector.connect(
    host="host.docker.internal",  # Kết nối đến MySQL trên host
    user="root",
    password="",
    database="data_quality_db"
)

cursor = conn.cursor()

# ======================
# SQL Validation Queries
# ======================

queries = {
    "total_rows": """
        SELECT COUNT(*)
        FROM github_repos
    """,

    "missing_language": """
        SELECT COUNT(*)
        FROM github_repos
        WHERE language IS NULL
    """,

    "negative_stars": """
        SELECT COUNT(*)
        FROM github_repos
        WHERE stars < 0
    """,

    "top_languages": """
        SELECT language,
               COUNT(*) AS repo_count
        FROM github_repos
        GROUP BY language
        ORDER BY repo_count DESC
        LIMIT 10
    """
}

results = {}

# ======================
# Execute queries
# ======================

for name, query in queries.items():

    print("\n" + "=" * 50)
    print(name.upper())
    print("=" * 50)

    cursor.execute(query)

    rows = cursor.fetchall()

    print(rows)

    results[name] = rows

cursor.close()
conn.close()

print("\nSQL Validation completed!")