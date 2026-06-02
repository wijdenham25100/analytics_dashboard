import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

st.title("📊 GitHub Repository Dashboard")

conn = sqlite3.connect("github.db")
df = pd.read_sql("SELECT * FROM repositories", conn)

# KPI-Karten oben
col1, col2, col3 = st.columns(3)
col1.metric("Anzahl Repos", len(df))
col2.metric("Ø Stars", int(df["stars"].mean()))
col3.metric("Ø Forks", int(df["forks"].mean()))

# Diagramm 1: Top 10 nach Stars
st.subheader("🌟 Top 10 Repositories nach Stars")
top10 = df.nlargest(10, "stars")
fig = px.bar(top10, x="name", y="stars", color="stars")
st.plotly_chart(fig)

# Diagramm 2: Stars vs. Forks
st.subheader("🔁 Stars vs. Forks")
fig2 = px.scatter(df, x="stars", y="forks", hover_name="name", size="open_issues")
st.plotly_chart(fig2)

# Tabelle
st.subheader("📋 Alle Daten")
st.dataframe(df)