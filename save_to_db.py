import pandas as pd
import sqlite3

df = pd.read_csv("repos.csv")
conn = sqlite3.connect("github.db")
df.to_sql("repositories", conn, if_exists="replace", index=False)
conn.close()
print("Datenbank erstellt!")

conn = sqlite3.connect("github.db")
result = pd.read_sql("SELECT name, stars FROM repositories ORDER BY stars DESC LIMIT 10", conn)
print(result)