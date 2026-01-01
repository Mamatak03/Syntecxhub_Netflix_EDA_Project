
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

DATA_PATH = "data/netflix_titles.csv"
PLOT_PATH = "outputs/plots"
SUMMARY_PATH = "outputs/summary_report.txt"

os.makedirs(PLOT_PATH, exist_ok=True)
sns.set(style="whitegrid")

df = pd.read_csv(DATA_PATH)
df.drop_duplicates(inplace=True)

df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
df['year_added'] = df['date_added'].dt.year

movies = df[df['type'] == 'Movie']
tv = df[df['type'] == 'TV Show']

# Content type distribution
type_counts = df['type'].value_counts()
type_counts.plot(kind='bar', title='Content Type Distribution')
plt.savefig(f"{PLOT_PATH}/content_type_distribution.png")
plt.close()

# Yearly growth
year_counts = df['year_added'].value_counts().sort_index()
year_counts.plot(title='Content Growth Over Years')
plt.savefig(f"{PLOT_PATH}/content_growth_over_years.png")
plt.close()

# Top genres
genres = df['listed_in'].str.split(', ').explode().value_counts().head(10)
genres.plot(kind='barh', title='Top 10 Genres')
plt.savefig(f"{PLOT_PATH}/top_genres.png")
plt.close()

# Movie runtime
movies['duration_min'] = movies['duration'].str.replace(' min', '').astype(float)
movies['duration_min'].plot(kind='hist', bins=30, title='Movie Runtime Distribution')
plt.savefig(f"{PLOT_PATH}/runtime_distribution_movies.png")
plt.close()

with open(SUMMARY_PATH, 'w') as f:
    f.write("Netflix EDA Summary\n")
    f.write("===================\n")
    f.write(f"Total titles: {len(df)}\n")
    f.write(f"Movies: {len(movies)}\n")
    f.write(f"TV Shows: {len(tv)}\n")
    f.write("\nTop Genres:\n")
    for g, c in genres.items():
        f.write(f"{g}: {c}\n")

print("EDA completed successfully")
