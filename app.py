from flask import Flask, render_template, request
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

# 📂 Load dataset
df = pd.read_csv("data/netflix_titles.csv")

# 🔧 Data cleaning
df['country'] = df['country'].fillna("Unknown")
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
df['year_added'] = df['date_added'].dt.year

@app.route('/', methods=["GET", "POST"])
def home():

    filtered_df = df.copy()

    # 🔥 FILTER LOGIC
    if request.method == "POST":
        content_type = request.form.get("type")
        year = request.form.get("year")

        if content_type and content_type != "All":
            filtered_df = filtered_df[filtered_df['type'] == content_type]

        if year and year != "All":
            year = int(float(year))
            filtered_df = filtered_df[filtered_df['year_added'] == year]

    # 🧪 DEBUG (optional)
    print("Filtered Data Size:", filtered_df.shape)

    # 📊 GRAPH 1 - Growth
    plt.figure(figsize=(10,5))
    filtered_df['year_added'].value_counts().sort_index().plot(kind='line', marker='o')
    plt.title("Content Growth Over Years")
    plt.xlabel("Year")
    plt.ylabel("Count")
    plt.savefig("static/graph1.png")
    plt.close()

    # 📊 GRAPH 2 - Type
    plt.figure(figsize=(10,5))
    filtered_df['type'].value_counts().plot(kind='bar')
    plt.title("Movies vs TV Shows")
    plt.xlabel("Type")
    plt.ylabel("Count")
    plt.savefig("static/graph2.png")
    plt.close()

    # 📊 GRAPH 3 - Country
    plt.figure(figsize=(10,5))
    filtered_df['country'].value_counts().head(10).plot(kind='bar')
    plt.title("Top 10 Countries Producing Content")
    plt.xlabel("Country")
    plt.ylabel("Count")
    plt.xticks(rotation=45)
    plt.savefig("static/graph3.png")
    plt.close()

    # 🎯 Year dropdown values
    years = sorted(df['year_added'].dropna().astype(int).unique())

    return render_template("index.html", years=years)


if __name__ == "__main__":
    app.run(debug=True)