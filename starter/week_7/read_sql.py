import sqlite3

import pandas as pd

db = sqlite3.connect("movies.db")
print(pd.read_sql("SELECT rating, COUNT(*) AS n FROM ratings GROUP BY rating", db))
