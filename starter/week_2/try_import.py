import pandas as pd

from stats import mean_rating, row_count

small = pd.DataFrame({"rating": [4.0, 5.0, 3.0]})
print(row_count(small))
print(mean_rating(small))
