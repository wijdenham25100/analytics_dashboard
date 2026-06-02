import pandas as pd
import sqlite3

conn = sqlite3.connect("github.db")
df = pd.read_sql("SELECT * FROM repositories", conn)

# KPI 1: Durchschnittliche Stars
print("Ø Stars:", df["stars"].mean())

# KPI 2: Repos mit vielen Issues (möglicherweise aktive Community)
active = df[df["open_issues"] > 100]
print("Aktive Repos:", len(active))

# KPI 3: Repos nach Erstellungsjahr
df["year"] = pd.to_datetime(df["created_at"]).dt.year
print(df.groupby("year")["name"].count())