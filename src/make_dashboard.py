import base64
from io import BytesIO
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


# Get project paths (works no matter where you run the script from)
BASE_DIR = Path(__file__).resolve().parent.parent
csv_path = BASE_DIR / 'csv' / 'tmdb_top_rated_movies_cleaned.csv'
output_path = BASE_DIR / 'dashboard.html'

# Load cleaned data
df = pd.read_csv(csv_path)
df['release_date'] = pd.to_datetime(df['release_date'])

# Use a dark style for charts so they match the dashboard theme
plt.style.use('dark_background')


# Helper function: convert a matplotlib chart to base64 text
# This lets us put the chart directly inside the HTML file
def fig_to_base64():
    buffer = BytesIO()
    plt.tight_layout()
    plt.savefig(buffer, format='png', dpi=130, bbox_inches='tight', facecolor='#1e1e2f')
    plt.close()
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.read()).decode('utf-8')
    return image_base64


# -----------------------------
# Quick summary numbers
# -----------------------------
total_movies = len(df)
average_rating = round(df['vote_average'].mean(), 2)
average_votes = int(df['vote_count'].mean())
most_common_language = df['original_language'].value_counts().index[0].upper()
latest_year = int(df['release_year'].max())
earliest_year = int(df['release_year'].min())


# -----------------------------
# Chart 1: Top 10 highest rated movies (min 1000 votes)
# -----------------------------
top_rated = df[df['vote_count'] >= 1000].sort_values(
    ['vote_average', 'vote_count'], ascending=[False, False]
).head(10)

plt.figure(figsize=(9, 5), facecolor='#1e1e2f')
ax = plt.gca()
ax.set_facecolor('#1e1e2f')
plt.barh(top_rated['title'][::-1], top_rated['vote_average'][::-1], color='#4ea8de')
plt.xlabel('Average Rating')
plt.title('Top 10 Highest Rated Movies (1000+ votes)')
plt.xlim(8.3, 8.8)
chart_top_rated = fig_to_base64()


# -----------------------------
# Chart 2: Movies by decade
# -----------------------------
movies_per_decade = df['decade'].value_counts().sort_index()

plt.figure(figsize=(9, 4.5), facecolor='#1e1e2f')
ax = plt.gca()
ax.set_facecolor('#1e1e2f')
plt.bar(movies_per_decade.index.astype(str), movies_per_decade.values, color='#f4a261')
plt.xlabel('Decade')
plt.ylabel('Number of Movies')
plt.title('Top-Rated Movies by Decade')
plt.xticks(rotation=45)
chart_decade = fig_to_base64()


# -----------------------------
# Chart 3: Top languages
# -----------------------------
top_languages = df['original_language'].value_counts().head(10)

plt.figure(figsize=(9, 4.5), facecolor='#1e1e2f')
ax = plt.gca()
ax.set_facecolor('#1e1e2f')
plt.bar(top_languages.index.str.upper(), top_languages.values, color='#2a9d8f')
plt.xlabel('Language')
plt.ylabel('Number of Movies')
plt.title('Top 10 Languages')
chart_languages = fig_to_base64()


# -----------------------------
# Chart 4: Rating distribution
# -----------------------------
plt.figure(figsize=(8, 4.5), facecolor='#1e1e2f')
ax = plt.gca()
ax.set_facecolor('#1e1e2f')
plt.hist(df['vote_average'], bins=20, color='#9b5de5', edgecolor='#f1f1f1')
plt.xlabel('Average Rating')
plt.ylabel('Number of Movies')
plt.title('Rating Distribution')
chart_rating_dist = fig_to_base64()


# -----------------------------
# Chart 5: Popularity vs rating
# -----------------------------
plt.figure(figsize=(8, 4.5), facecolor='#1e1e2f')
ax = plt.gca()
ax.set_facecolor('#1e1e2f')
plt.scatter(df['popularity'], df['vote_average'], alpha=0.35, color='#f15bb5')
plt.xlabel('Popularity')
plt.ylabel('Average Rating')
plt.title('Popularity vs Average Rating')
chart_scatter = fig_to_base64()


# -----------------------------
# Chart 6: Movies by year
# -----------------------------
movies_per_year = df['release_year'].value_counts().sort_index()

plt.figure(figsize=(10, 4.5), facecolor='#1e1e2f')
ax = plt.gca()
ax.set_facecolor('#1e1e2f')
plt.plot(movies_per_year.index, movies_per_year.values, color='#00bbf9', linewidth=2)
plt.xlabel('Year')
plt.ylabel('Number of Movies')
plt.title('Top-Rated Movies by Release Year')
chart_year = fig_to_base64()


# -----------------------------
# Chart 7: Movies by rating category (extra visualization)
# -----------------------------
rating_order = ['8.0+', '7.0 - 7.9', '6.0 - 6.9', 'Below 6.0']
rating_counts = df['rating_category'].value_counts().reindex(rating_order, fill_value=0)

plt.figure(figsize=(8, 4.5), facecolor='#1e1e2f')
ax = plt.gca()
ax.set_facecolor('#1e1e2f')
plt.bar(rating_counts.index, rating_counts.values, color=['#00f5d4', '#00bbf9', '#fee440', '#f15bb5'])
plt.xlabel('Rating Category')
plt.ylabel('Number of Movies')
plt.title('Movies by Rating Category')
chart_rating_category = fig_to_base64()


# -----------------------------
# Top 10 popular movies table
# -----------------------------
top_popular = df.sort_values('popularity', ascending=False).head(10)[
    ['title', 'release_year', 'popularity', 'vote_average', 'vote_count']
]

table_rows = ''
for _, row in top_popular.iterrows():
    table_rows += f"""
    <tr>
        <td>{row['title']}</td>
        <td>{int(row['release_year'])}</td>
        <td>{round(row['popularity'], 2)}</td>
        <td>{round(row['vote_average'], 2)}</td>
        <td>{int(row['vote_count'])}</td>
    </tr>
    """


# -----------------------------
# Build simple HTML dashboard (dark theme)
# -----------------------------
html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>TMDB Top Rated Movies Dashboard</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 0;
            background-color: #12121c;
            color: #e6e6ef;
        }}
        .header {{
            background: linear-gradient(90deg, #1f1f35, #2a2a4a);
            color: #ffffff;
            padding: 28px 24px;
            border-bottom: 1px solid #33334d;
        }}
        .header h1 {{
            margin: 0 0 8px 0;
            font-size: 32px;
        }}
        .header p {{
            margin: 0;
            color: #cfcfe6;
        }}
        .container {{
            padding: 20px;
            max-width: 1300px;
            margin: 0 auto;
        }}
        .cards {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
            gap: 16px;
            margin-bottom: 24px;
        }}
        .card {{
            background: #1e1e2f;
            padding: 16px;
            border-radius: 12px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.25);
            border: 1px solid #32324a;
        }}
        .card h3 {{
            margin: 0;
            font-size: 14px;
            color: #b8b8d2;
            font-weight: normal;
        }}
        .card p {{
            margin: 10px 0 0 0;
            font-size: 28px;
            font-weight: bold;
            color: #7dd3fc;
        }}
        .grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(420px, 1fr));
            gap: 20px;
        }}
        .panel {{
            background: #1e1e2f;
            padding: 16px;
            border-radius: 12px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.25);
            border: 1px solid #32324a;
        }}
        .panel h2 {{
            margin-top: 0;
            font-size: 20px;
            color: #f2f2f8;
        }}
        .panel img {{
            width: 100%;
            height: auto;
            border-radius: 8px;
            border: 1px solid #2f2f45;
        }}
        .full {{
            grid-column: 1 / -1;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 10px;
        }}
        th, td {{
            border-bottom: 1px solid #3a3a55;
            padding: 10px;
            text-align: left;
            font-size: 14px;
        }}
        th {{
            background-color: #2a2a40;
            color: #d6d6eb;
        }}
        tr:hover {{
            background-color: #25253a;
        }}
        .note {{
            margin-top: 24px;
            background: #1e1e2f;
            padding: 18px;
            border-radius: 12px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.25);
            border: 1px solid #32324a;
        }}
        .note h2 {{
            margin-top: 0;
        }}
        .note li {{
            margin-bottom: 8px;
            color: #dcdceb;
        }}
        .footer {{
            margin-top: 20px;
            color: #9a9ab5;
            font-size: 13px;
            text-align: center;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>TMDB Top Rated Movies Dashboard</h1>
        <p>Dark-themed dashboard showing key insights from the cleaned TMDB top rated movies dataset.</p>
    </div>

    <div class="container">
        <div class="cards">
            <div class="card">
                <h3>Total Movies</h3>
                <p>{total_movies}</p>
            </div>
            <div class="card">
                <h3>Average Rating</h3>
                <p>{average_rating}</p>
            </div>
            <div class="card">
                <h3>Average Vote Count</h3>
                <p>{average_votes}</p>
            </div>
            <div class="card">
                <h3>Most Common Language</h3>
                <p>{most_common_language}</p>
            </div>
            <div class="card">
                <h3>Year Range</h3>
                <p style="font-size:22px;">{earliest_year} - {latest_year}</p>
            </div>
        </div>

        <div class="grid">
            <div class="panel">
                <h2>Top 10 Highest Rated Movies</h2>
                <img src="data:image/png;base64,{chart_top_rated}" alt="Top rated movies chart">
            </div>

            <div class="panel">
                <h2>Movies by Decade</h2>
                <img src="data:image/png;base64,{chart_decade}" alt="Movies by decade chart">
            </div>

            <div class="panel">
                <h2>Top 10 Languages</h2>
                <img src="data:image/png;base64,{chart_languages}" alt="Top languages chart">
            </div>

            <div class="panel">
                <h2>Rating Distribution</h2>
                <img src="data:image/png;base64,{chart_rating_dist}" alt="Rating distribution chart">
            </div>

            <div class="panel">
                <h2>Movies by Rating Category</h2>
                <img src="data:image/png;base64,{chart_rating_category}" alt="Movies by rating category chart">
            </div>

            <div class="panel">
                <h2>Popularity vs Rating</h2>
                <img src="data:image/png;base64,{chart_scatter}" alt="Popularity vs rating chart">
            </div>

            <div class="panel full">
                <h2>Movies by Release Year</h2>
                <img src="data:image/png;base64,{chart_year}" alt="Movies by year chart">
            </div>

            <div class="panel full">
                <h2>Top 10 Most Popular Movies</h2>
                <table>
                    <thead>
                        <tr>
                            <th>Title</th>
                            <th>Year</th>
                            <th>Popularity</th>
                            <th>Rating</th>
                            <th>Vote Count</th>
                        </tr>
                    </thead>
                    <tbody>
                        {table_rows}
                    </tbody>
                </table>
            </div>
        </div>

        <div class="note">
            <h2>Key Takeaways</h2>
            <ul>
                <li>Classic movies like <em>The Shawshank Redemption</em> and <em>The Godfather</em> rank among the highest rated (with enough votes).</li>
                <li>Recent decades have more movies in this top-rated list.</li>
                <li>English is the most common language, but many other languages appear too.</li>
                <li>Popularity and rating are different measures, so a popular movie is not always the highest rated.</li>
                <li>Most movies fall into the middle-to-high rating categories (especially around 6.0-7.9).</li>
            </ul>
        </div>

        <div class="footer">
            Built with Python, Pandas, and Matplotlib.
        </div>
    </div>
</body>
</html>
"""


# Save dashboard
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(html)

print('Dashboard saved to', output_path)
