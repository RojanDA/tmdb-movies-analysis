# TMDB Top Rated Movies Analysis

## About this project
This is a simple data analysis project using the TMDB top rated movies dataset (`csv/tmdb_top_rated_movies.csv`). The project checks the data, cleans it, and creates basic visualizations to understand patterns in top-rated movies.

The analysis is done in three Jupyter notebooks:

- `src/01_check.ipynb` - checks the dataset (shape, columns, missing values, duplicates, and basic stats)
- `src/02_clean.ipynb` - cleans the dataset and saves a cleaned version
- `src/03_visualization.ipynb` - explores the cleaned data with charts and answers key questions

## Dataset
The dataset contains 10,000 movies with these columns:

- `id` - movie ID
- `original_language` - original language of the movie
- `overview` - short movie description
- `release_date` - release date
- `title` - movie title
- `popularity` - TMDB popularity score
- `vote_average` - average rating
- `vote_count` - number of votes

## What was done
- Checked for missing values and duplicates
- Removed duplicate movie records (based on movie ID)
- Converted `release_date` to a proper date format
- Removed rows with missing release dates
- Created `release_year` and `decade` columns for analysis
- Saved the cleaned data as `csv/tmdb_top_rated_movies_cleaned.csv`

## Questions this project answers
1. **What are the top 10 highest rated movies?** (using movies with at least 1000 votes for a fair comparison)
2. **How many top-rated movies were released in each decade?**
3. **Which languages are most common in the top-rated movies list?**
4. **What are the most popular movies?** (based on TMDB popularity score)
5. **How are movie ratings distributed?**
6. **Do more popular movies also have higher ratings?**
7. **Which years have the most top-rated movies?**
8. **How many movies fall into each rating category?** (8.0+, 7.0-7.9, 6.0-6.9, Below 6.0)

## Main findings
- Classic movies like *The Shawshank Redemption* and *The Godfather* are among the highest rated (when considering movies with enough votes).
- Recent decades (2000s, 2010s, and 2020s) contain more movies in this top-rated list.
- English is the most common language, but the list includes many other languages.
- Popularity and rating are different: a movie can be popular now without having the highest average rating.
- Most ratings in this dataset fall around the 6 to 8 range.

## Tools used
- Python
- Pandas (data loading, cleaning, and analysis)
- Matplotlib (visualizations)
- Jupyter Notebook

## Dashboard
This project also includes a simple dark-themed HTML dashboard:
- `src/make_dashboard.py` - creates the dashboard from the cleaned CSV
- `dashboard.html` - ready-to-open dashboard with key metrics, charts, and a top-popular-movies table

![TMDB dashboard overview](image/tmdb-dashboard-1.png)

![TMDB dashboard charts](image/tmdb-dashboard-2.png)

![TMDB dashboard tables](image/tmdb-dashboard-3.png)

To regenerate the dashboard:

```powershell
.\.venv\Scripts\python src/make_dashboard.py
```

## How to run

A virtual environment is included in `.venv` with all required libraries installed.

If you need to reinstall the dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

1. Open the notebooks in the `src/` folder in order:
   - `01_check.ipynb`
   - `02_clean.ipynb`
   - `03_visualization.ipynb`
2. Run the cells from top to bottom.
3. The cleaning notebook creates `csv/tmdb_top_rated_movies_cleaned.csv`, which is used by the visualization notebook.
4. (Optional) Regenerate the dashboard:

```powershell
.\.venv\Scripts\python.exe src/make_dashboard.py
```

Then open `dashboard.html` in a browser.
