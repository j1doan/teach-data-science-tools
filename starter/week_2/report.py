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
