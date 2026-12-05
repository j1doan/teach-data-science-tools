import pandas as pd

RATINGS = pd.DataFrame({
    "userId": [1, 1, 2, 2, 3, 4],
    "movieId": [10, 20, 10, 30, 30, 30],
    "rating": [4.0, 5.0, 3.0, 2.0, 4.0, 3.0],
    "timestamp": [1, 2, 3, 4, 5, 6],
})
