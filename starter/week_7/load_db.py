import sqlite3
from pathlib import Path

import pandas as pd

Path("movies.db").unlink(missing_ok=True)
db = sqlite3.connect("movies.db")
db.executescript(Path("sql/schema.sql").read_text())
movies = pd.read_csv("data/movies.csv").rename(columns={"movieId": "movie_id"})
ratings = pd.read_csv("data/ratings.csv").rename(
    columns={"userId": "user_id", "movieId": "movie_id", "timestamp": "rating_time"}
)
movies.to_sql("movies", db, if_exists="append", index=False)
ratings.to_sql("ratings", db, if_exists="append", index=False)
db.commit()
db.close()
