import requests
import pandas as pd

TOKEN = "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"
HEADERS = {"Authorization": f"token {TOKEN}"}

# Beispiel: Top Python Repos abrufen
url = "https://api.github.com/search/repositories?q=language:python&sort=stars&per_page=50"
response = requests.get(url, headers=HEADERS)
data = response.json()["items"]

# In Tabelle umwandeln
df = pd.DataFrame([{
    "name": r["name"],
    "stars": r["stargazers_count"],
    "forks": r["forks_count"],
    "open_issues": r["open_issues_count"],
    "created_at": r["created_at"],
    "updated_at": r["updated_at"]
} for r in data])

df.to_csv("repos.csv", index=False)
print("Fertig! repos.csv gespeichert")