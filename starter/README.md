# Starter code

Every code listing printed in the student worksheets, followed by the listings and commands that appear only on slides and two instructor demonstrations. Blanks and `...` are as printed. Terminal output and instructor answer keys are left out. Students copy only `week_2/top_movies.py`, `week_7/load_db.py`, `week_7/run_sql.py` and `week_7/read_sql.py`. They type every other file from the web pages, and the copies here serve as a reference. The folders `week_N/` hold the same starting files in ready-to-copy form, together with the supplied scripts.

## Files

| File | Source |
|----|----|
| `week_1/stats.py` | `handouts/week_1/thurs.tex` |
| `week_2/stats.py` | `handouts/week_2/tues.tex` |
| `week_2/try_import.py` | `handouts/week_2/tues.tex` |
| `week_2/mean.py` | `handouts/week_2/thurs.tex` |
| `week_2/report.py` | `handouts/week_2/thurs.tex` |
| `week_3/.gitignore` | `handouts/week_3/tues.tex` |
| `week_3/README.md` | `handouts/week_3/thurs.tex` |
| `week_4/tests/test_stats.py` | `handouts/week_4/tues.tex` |
| `week_5/Dockerfile` | `handouts/week_5/thurs.tex` |
| `week_10/practice.py` | `handouts/week_10/tues.tex` |
| `week_2/top_movies.py` | `instructor/movie-stats/top_movies.py`, first comment line removed |
| `week_6/week6/long_job.py` | `instructor/movie-stats/week6/long_job.py` |
| `week_7/sql/schema.sql` | `instructor/movie-stats/sql/schema.sql` |
| `week_7/load_db.py` | `instructor/movie-stats/load_db.py` |
| `week_7/run_sql.py` | `instructor/movie-stats/run_sql.py` |
| `week_7/read_sql.py` | `instructor/movie-stats/read_sql.py` |

## Worksheet listings

### Week 1, Tuesday

```text
wsl --install
```

```text
python3 --version
```

```text
cd
mkdir practice
cd practice
nano note.txt
ls
```

```text
cp note.txt copy.txt
mkdir backup
cp copy.txt backup/
ls
ls backup
```

```text
cd
mkdir movie-stats
cd movie-stats
mkdir data
```

```text
cp FOLDER/ratings.csv data/
cp FOLDER/movies.csv data/
```

### Week 1, Thursday

```text
cd ~/movie-stats
nano notes.txt
cat notes.txt
```

```python
import csv
import sys

with open(sys.argv[1], newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

print("rows:", len(rows))
print("columns:", ", ".join(rows[0].keys()))
total = sum(float(row["rating"]) for row in rows)
print(f"mean rating: {total / len(rows):.2f}")
```

```text
python3 stats.py data/ratings.csv
```

### Week 2, Tuesday

```text
cd ~/movie-stats
code .
```

```text
python3 -m venv .venv
source .venv/bin/activate
pip install pandas
pip freeze > requirements.txt
```

```python
import pandas as pd
ratings = pd.read_csv("data/ratings.csv")
```

```python
len(ratings)
```

```python
list(ratings.columns)
```

```python
ratings["rating"].mean()
```

```python
import sys

import pandas as pd


def load_ratings(path):
    return ______________________


def row_count(ratings):
    return ______________________


def column_names(ratings):
    return ______________________


def mean_rating(ratings):
    return float(______________________)


def main():
    ratings = load_ratings(sys.argv[1])
    print("rows:", row_count(ratings))
    print("columns:", ", ".join(column_names(ratings)))
    print(f"mean rating: {mean_rating(ratings):.2f}")


if __name__ == "__main__":
    main()
```

```python
import pandas as pd

from stats import mean_rating, row_count

small = pd.DataFrame({"rating": [4.0, 5.0, 3.0]})
print(row_count(small))
print(mean_rating(small))
```

```text
deactivate
python3 -m venv ~/practice-env
source ~/practice-env/bin/activate
pip install -r requirements.txt
deactivate
source .venv/bin/activate
```

### Week 2, Thursday

```python
def mean(values):
    return sum(values) / len(values)
def report(ratings):
    print(mean(ratings))
report([])
```

```python
import pandas as pd


def load():
    return pd.DataFrame({"movieId": [10, 20, 10], "rating": [4.0, 5.0, 3.0]})


def count_rows(ratings):
    return len(ratings)


def mean_rating(ratings):
    return float(ratings["Rating"].mean())


ratings = load()
print(count_rows(ratings))
print(mean_rating(ratings))
```

```python
from stats import load_ratings, mean_rating
```

```python
ratings = load_ratings("data/ratings.csv")
```

```python
mean_rating(ratings)
```

### Week 3, Tuesday

```text
git --version
git config --global user.name "Your Name"
git config --global user.email "you@example.edu"
git config --global init.defaultBranch main
git config --global core.editor nano
cd ~/movie-stats
pwd
ls
```

```text
data/
.venv/
.env
__pycache__/
movies.db
```

```text
git add .
git commit -m "Add project files"
```

```python
# Print the three summary lines.
```

```text
git status
git diff
git add .
git commit -m "Add comment to main"
git log --oneline
```

### Week 3, Thursday

```text
cd ~/movie-stats
git remote add origin URL
git push -u origin main
```

```text
# movie-stats

One paragraph that states the purpose of the project.
The data folder is not stored in the repository.

## Run

    source .venv/bin/activate
    python3 stats.py data/ratings.csv
```

```text
git status
git add .
git commit -m "Add README"
git push
git status
```

```text
cd ~
git clone URL movie-stats-copy
cd movie-stats-copy
ls
```

```text
git add .
git commit -m "Add note from the copy"
git push
cd ~/movie-stats
git pull
git log --oneline
```

### Week 4, Tuesday

```text
cd ~/movie-stats
source .venv/bin/activate
pip install pytest
pip freeze > requirements.txt
mkdir tests
```

```python
import pandas as pd

from stats import mean_rating, row_count

RATINGS = pd.DataFrame(
    {"userId": [1, 1, 2], "movieId": [10, 20, 10],
     "rating": [4.0, 5.0, 3.0], "timestamp": [1, 2, 3]})


def test_row_count():
    assert row_count(RATINGS) == 3


def test_mean_rating():
    assert mean_rating(RATINGS) == 4.0
```

```python
def test_mean_rating_one_row():
    assert mean_rating(RATINGS.head(1)) == 4.0


def test_mean_rating_empty():
    with pytest.raises(ValueError):
        mean_rating(RATINGS.head(0))
```

```python
    if len(ratings) == 0:
        raise ValueError("no ratings")
```

```text
python -c "from stats import mean_rating; help(mean_rating)"
```

```python
def f(d):
    x = d["rating"].max()
    return x
```

```text
test_row_count            passed
test_mean_rating          passed
test_mean_rating_empty    failed
```

```text
python -m pytest
git status
git diff
git add .
git commit -m "Add tests and docstring"
git push
```

### Week 4, Thursday

```text
git status
python -c "import pandas as pd; from stats import mean_rating; mean_rating(pd.DataFrame({'rating': []}))"
```

```python
def test_ratings_per_movie():
    assert ratings_per_movie(RATINGS)[10] == 2


def test_ratings_per_movie_total():
    assert ratings_per_movie(RATINGS).sum() == 3
```

```text
git add .
git commit -m "Add tests for ratings_per_movie"
```

```python
def ratings_per_movie(ratings):
    return ratings.count_by("movieId")
```

```text
In stats.py, write ratings_per_movie(ratings).
ratings is the DataFrame from load_ratings.
Return a pandas Series with the number of
ratings for each movieId, indexed by movieId.
Change no other code.
```

```text
git add .
git commit -m "Add ratings_per_movie"
```

```python
def test_row_count_empty():
    assert row_count(RATINGS.head(0)) == 0


def test_column_names():
    assert column_names(RATINGS) == ["userId", "movieId", "rating", "timestamp"]
```

```text
python -m pytest
git status
git diff
git add .
git commit -m "Finish tests, docstrings and note"
git push
```

### Week 5, Tuesday

```text
docker --version
docker run hello-world
```

```text
docker run -it python
```

```python
import os
open("note.txt", "w").write("hi")
os.path.exists("note.txt")
```

```python
import os
os.path.exists("note.txt")
```

```python
def mean(values):
    return sum(values) / len(values)

mean([1, 2, 6])
```

```text
docker run -v "$(pwd):/work" python ls /work
```

```text
docker run -d --name web python python -u -m http.server
docker logs web
docker stop web
docker rm web
docker ps -a
```

### Week 5, Thursday

```text
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt stats.py ./
RUN pip install -r requirements.txt
CMD ["python", "stats.py", "data/ratings.csv"]
```

```text
docker build -t movie-stats:week5 .
```

```text
docker run movie-stats:week5
```

```text
docker run -v "$(pwd)/data:/app/data" movie-stats:week5
```

```text
git add .
git commit -m "Add Dockerfile"
git push
```

```text
docker run movie-stats:week5 ls /app
```

### Week 6, Tuesday

```text
ssh USERNAME@HOST
pwd
ls
exit
```

```text
git clone https://github.com/ORG/movie-stats-USERNAME.git \
    movie-stats
cd movie-stats
ls
```

```text
cd ~/movie-stats
scp requirements.txt USERNAME@HOST:
scp USERNAME@HOST:requirements.txt ~/
scp -r data USERNAME@HOST:movie-stats/
```

```text
date; sleep 600; date
```

### Week 6, Thursday

```text
cd ~/movie-stats
ls
```

```text
cd ~/movie-stats
python stats.py data/ratings.csv
```

```python
import time

for i in range(20):
    print(time.strftime("%H:%M:%S"), flush=True)
    if i < 19:
        time.sleep(30)
```

```text
git add .
git commit -m "Add long job"
git push
```

```text
cd ~/movie-stats
git pull
ls week6
```

```text
cd ~/movie-stats
python stats.py data/ratings.csv > week6/stats_output.txt
cat week6/stats_output.txt
cd week6
python3 long_job.py > job_output.txt
```

```text
scp USERNAME@HOST:movie-stats/week6/stats_output.txt week6/
```

```text
cd ~/movie-stats
scp USERNAME@HOST:movie-stats/week6/job_output.txt week6/
cat week6/job_output.txt
git add .
git commit -m "Add Week 6 outputs"
git push
```

### Week 7, Tuesday

```sql
CREATE TABLE movies (
    movie_id INTEGER PRIMARY KEY,
    title TEXT,
    genres TEXT
);
CREATE TABLE ratings (
    user_id INTEGER,
    movie_id INTEGER REFERENCES movies (movie_id),
    rating REAL,
    rating_time INTEGER
);
```

```sql
SELECT COUNT(*) FROM movies;
SELECT COUNT(*) FROM ratings;
```

```text
cd ~/movie-stats
source .venv/bin/activate
python load_db.py
```

```sql
-- 2 Ten newest ratings
```

### Week 7, Thursday

```sql
SELECT movies.title, ratings.rating
FROM ratings
INNER JOIN movies
  ON ratings.movie_id = movies.movie_id
WHERE ratings.user_id = 1;
```

```python
"""SELECT movies.title, COUNT(*) AS n FROM ratings
INNER JOIN movies ON ratings.movie_id = movies.movie_id
GROUP BY movies.movie_id ORDER BY n DESC LIMIT 10"""
```

```sql
SELECT movies.title, COUNT(ratings.movie_id) AS n
FROM movies
LEFT JOIN ratings ON ratings.movie_id = movies.movie_id
GROUP BY movies.movie_id
ORDER BY n
LIMIT 20;
```

```text
python stats.py data/ratings.csv
python -m pytest
docker build -t movie-stats:week5 .
docker run -v "$(pwd)/data:/app/data" movie-stats:week5
python load_db.py
python run_sql.py sql/queries.sql
python read_sql.py
```

```text
git add .
git commit -m "Add SQLite queries"
git push
```

### Week 8, Tuesday

```text
mkdir -p ~/partner
cd ~/partner
git clone URL
cd movie-stats-USERNAME
cat README.md
```

```text
cp -r ~/movie-stats/data .
```

### Week 8, Thursday

```text
git status
git diff
git add .
git commit -m "Add setup steps to README"
git push
```

```text
pip install pytest
pip freeze > requirements.txt
```

```text
cd ~/partner
git clone URL check2
cd check2
cp -r ~/movie-stats/data .
cat README.md
```

### Week 9, Tuesday

```text
# movie-stats
Python program that reports statistics on movie ratings.
Data: MovieLens ml-latest-small, not included.

    python3 stats.py data/ratings.csv
    python -m pytest

My part: ...
```

```text
git add .
git commit -m "Describe project in README"
git push
```

### Week 9, Thursday

```python
def mean_rating(ratings):
    if len(ratings) == 0:
        raise ValueError("no ratings")
    return float(ratings["rating"].mean())
```

### Week 10, Tuesday

```text
mkdir ~/mock
cd ~/mock
source ~/movie-stats/.venv/bin/activate
```

```python
import pandas as pd

RATINGS = pd.DataFrame({
    "userId": [1, 1, 2, 2, 3, 4],
    "movieId": [10, 20, 10, 30, 30, 30],
    "rating": [4.0, 5.0, 3.0, 2.0, 4.0, 3.0],
    "timestamp": [1, 2, 3, 4, 5, 6],
})
```

```text
python -m pytest test_practice.py
```

### Week 10, Thursday

```text
cd ~/movie-stats
source .venv/bin/activate
git log --oneline
python -m pytest
```

## Slide-only listings

### `slides/02_search_stats_script.tex`

```python
import sys

print(sys.argv)
```

### `slides/03_venv_scripts.tex`

```python
import sys
import pandas as pd
def load_ratings(path):
    return pd.read_csv(path)
def row_count(ratings):
    return len(ratings)
def column_names(ratings):
    return list(ratings.columns)
def mean_rating(ratings):
    return float(ratings["rating"].mean())
```

### `slides/04_debugging_notebooks.tex`

```python
def mean(values):
    print("values", values, len(values))
    return sum(values) / len(values)
```

```python
import pandas as pd
ratings = pd.DataFrame({"rating": [4.0]})
print(ratings["Rating"])
```

### `slides/06_github_push.tex`

```text
gh --version
gh auth login
```

```text
$ git add .
$ git commit -m "Resolve title conflict"
$ git push
```

### `slides/07_pytest_docstrings.tex`

```python
def mean_rating(ratings):
    """Average the rating column.

    Argument: a DataFrame of ratings.
    Return value: the mean as a decimal number.
    Raises ValueError for a DataFrame with zero rows.
    """
```

### `slides/08_ai_assistants.tex`

```text
git restore stats.py
git status
```

### `slides/09_docker_containers.tex`

```text
docker images
```

```text
docker ps
docker ps -a
```

### `slides/10_docker_images.tex`

```text
docker run -v "$(pwd)/data:/app/data" \
  movie-stats:week5
```

```text
git status
git add .
git commit -m "Add Dockerfile"
git push
```

### `slides/11_ssh_tmux.tex`

```text
$ cd ~/movie-stats
$ scp requirements.txt USERNAME@HOST:
$ scp USERNAME@HOST:requirements.txt ~/
$ scp -r data USERNAME@HOST:movie-stats/
```

```text
$ tmux new -s job
   (Ctrl-b, then d)
[detached (from session job)]
$ tmux attach -t job
$ exit
[exited]
```

```text
$ tmux new -s job
$ date
...
[detached (from session job)]
$ tmux ls
job: 1 windows ...
$ tmux attach -t job
```

### `slides/12_dsmlp_jobs.tex`

```text
$ ssh USERNAME@HOST
$ LAUNCH_COMMAND          #
  ...
$ cd ~/movie-stats        # inside the container
$ ls
$ exit
```

```text
$ cd ~/movie-stats
$ scp USERNAME@HOST:movie-stats/week6/stats_output.txt week6/
$ scp USERNAME@HOST:movie-stats/week6/job_output.txt week6/
```

### `slides/13_sqlite_queries.tex`

```sql
SELECT title, genres
FROM movies
LIMIT 3;
```

```sql
SELECT user_id, movie_id
FROM ratings
WHERE rating = 5.0;
```

```sql
SELECT *
FROM ratings
ORDER BY rating_time DESC
LIMIT 10;
```

```sql
SELECT COUNT(*) FROM ratings
WHERE rating = 5.0;

SELECT AVG(rating) FROM ratings;

SELECT MIN(rating), MAX(rating), SUM(rating)
FROM ratings;
```

```sql
SELECT movie_id, COUNT(*) AS n
FROM ratings
GROUP BY movie_id
ORDER BY n DESC
LIMIT 3;
```

### `slides/14_sqlite_joins.tex`

```sql
CREATE TABLE movies (
    movie_id INTEGER PRIMARY KEY,
    ...
);
CREATE TABLE ratings (
    ...
    movie_id INTEGER REFERENCES movies (movie_id),
    ...
);
```

```sql
SELECT movies.title, ratings.rating
FROM ratings
INNER JOIN movies
  ON ratings.movie_id = movies.movie_id;
```

```sql
SELECT movies.title, COUNT(*) AS n
FROM ratings
INNER JOIN movies
  ON ratings.movie_id = movies.movie_id
GROUP BY movies.movie_id
ORDER BY n DESC
LIMIT 10;
```

```python
import sqlite3

import pandas as pd

db = sqlite3.connect("movies.db")
print(pd.read_sql("SELECT rating, COUNT(*) AS n "
                  "FROM ratings GROUP BY rating", db))
```

### `slides/16_final_submission.tex`

```text
## Setup
Put ratings.csv and movies.csv in data/.

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
```

```text
## Run
    python3 stats.py data/ratings.csv
    python -m pytest
    docker build -t movie-stats:week5 .
    docker run -v "$(pwd)/data:/app/data" movie-stats:week5
    python3 load_db.py
    python3 run_sql.py sql/queries.sql
```

### `slides/17_internships_resume.tex`

```text
# movie-stats
Python program that reports statistics on movie ratings.
Data: MovieLens ml-latest-small, not included.

    python3 stats.py data/ratings.csv
    python -m pytest

My part: functions and tests. ratings_per_movie is AI-written.
```

### `slides/18_behavioral_explaining.tex`

```python
def top_movies(ratings, n):
    counts = ratings.groupby("movieId").size()
    ordered = counts.sort_values(ascending=True)
    return ordered.head(n)
```

### `slides/02_search_stats_script.tex`, help commands

```text
man head
python3
>>> help(round)
>>> quit()
```

## Commands inside slide terminal examples

Commands shown in terminal examples that appear in no listing above.

### `slides/01_files_folders.tex`

```text
ls data
```

### `slides/02_search_stats_script.tex`

```text
head -n 1 data/ratings.csv
python3 args.py data/ratings.csv
```

### `slides/03_venv_scripts.tex`

```text
which python3
cat requirements.txt
python3 try_import.py
```

### `slides/05_git_local_history.tex`

```text
git init
```

### `slides/06_github_push.tex`

```text
git pull --no-rebase
```

### `slides/12_dsmlp_jobs.tex`

```text
tmux attach -t job
cat job_output.txt
```

### `slides/13_sqlite_queries.tex`

```text
python run_sql.py sql/check.sql
```

## Instructor demonstration commands

### `instructor/week_3/thurs.tex`

```text
cd ~
git clone URL demo-a
cd demo-a
echo "Ratings project" > README.md
git add .
git commit -m "Add title"
git push -u origin main
cd ~
git clone URL demo-b
cd demo-a
echo "Movie ratings" > README.md
git add .
git commit -m "Rename in demo-a"
git push
```

### `instructor/week_5/tues.tex`

```text
docker pull python
docker run -d --name web python python -u -m http.server
docker logs web
docker stop web
docker rm web
docker run -v "$(pwd):/work" python ls /work
```

## Supplied scripts

### `week_2/top_movies.py`

```python
import sys

import pandas as pd


def top_movies(ratings, n):
    counts = ratings.groupby("movieId").size()
    ordered = counts.sort_values(ascending=True)
    return ordered.head(n)


if __name__ == "__main__":
    print(top_movies(pd.read_csv(sys.argv[1]), 10))
```

### `week_6/week6/long_job.py`

```python
import time

for i in range(20):
    print(time.strftime("%H:%M:%S"), flush=True)
    if i < 19:
        time.sleep(30)
```

### `week_7/sql/schema.sql`

```sql
CREATE TABLE movies (
    movie_id INTEGER PRIMARY KEY,
    title TEXT,
    genres TEXT
);
CREATE TABLE ratings (
    user_id INTEGER,
    movie_id INTEGER REFERENCES movies (movie_id),
    rating REAL,
    rating_time INTEGER
);
```

### `week_7/load_db.py`

```python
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
```

### `week_7/run_sql.py`

```python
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
```

### `week_7/read_sql.py`

```python
import sqlite3

import pandas as pd

db = sqlite3.connect("movies.db")
print(pd.read_sql("SELECT rating, COUNT(*) AS n FROM ratings GROUP BY rating", db))
```
