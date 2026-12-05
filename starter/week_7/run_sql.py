import sqlite3
import sys
from pathlib import Path

db = sqlite3.connect("movies.db")
# shortcut: splits on ";", so a query must not contain a semicolon inside text.
for query in Path(sys.argv[1]).read_text().split(";"):
    if query.strip():
        print(query.strip())
        for row in db.execute(query):
            print(row)
        print()
