import requests
import pandas as pd
from datetime import datetime
from pathlib import Path

url = "https://api.github.com/search/repositories"

params = {
    "q": "stars:>10000",
    "sort": "stars",
    "order": "desc",
    "per_page": 100
}

response = requests.get(url, params=params)

print("Status code:", response.status_code)

data = response.json()

repos = []

for repo in data["items"]:
    repos.append({
        "id": repo["id"],
        "name": repo["name"],
        "full_name": repo["full_name"],
        "language": repo["language"],
        "stars": repo["stargazers_count"],
        "forks": repo["forks_count"],
        "created_at": repo["created_at"]
    })

df = pd.DataFrame(repos)

# Lấy thư mục gốc của project
BASE_DIR = Path(__file__).resolve().parent.parent

# Tạo thư mục data nếu chưa có
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

filename = DATA_DIR / f"github_repos_{timestamp}.csv"

df.to_csv(filename, index=False)

print(f"Saved: {filename}")
print(df.head())