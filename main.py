import pandas as pd

# Load dataset
df = pd.read_csv("data/netflix_titles.csv")

# Show first rows
print(df.head())

# Info
print(df.info())

# Shape
print("Shape:", df.shape)
# Check missing values
print("\nMissing Values:\n", df.isnull().sum())
df['director'] = df['director'].fillna("Unknown")
df['cast'] = df['cast'].fillna("Unknown")
df['country'] = df['country'].fillna("Unknown")
df['rating'] = df['rating'].fillna("Not Rated")

df['date_added'] = pd.to_datetime(df['date_added'].str.strip(), errors='coerce')

print("\nCleaning Done ✅")
import matplotlib.pyplot as plt

df['year_added'] = df['date_added'].dt.year

df['year_added'].value_counts().sort_index().plot(kind='line')

plt.title("Content Added Over Years")
plt.xlabel("Year")
plt.ylabel("Count")
plt.show()
# Top 10 countries
df['country'].value_counts().head(10).plot(kind='bar')

plt.title("Top 10 Countries Producing Content")
plt.xlabel("Country")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.show()