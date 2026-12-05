import pandas as pd

from stats import mean_rating, row_count

RATINGS = pd.DataFrame(
    {"userId": [1, 1, 2], "movieId": [10, 20, 10],
     "rating": [4.0, 5.0, 3.0], "timestamp": [1, 2, 3]})


def test_row_count():
    assert row_count(RATINGS) == 3


def test_mean_rating():
    assert mean_rating(RATINGS) == 4.0
