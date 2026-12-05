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
