import sys

import pandas as pd


def top_movies(ratings, n):
    counts = ratings.groupby("movieId").size()
    ordered = counts.sort_values(ascending=True)
    return ordered.head(n)


if __name__ == "__main__":
    print(top_movies(pd.read_csv(sys.argv[1]), 10))
