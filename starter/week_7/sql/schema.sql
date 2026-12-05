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
