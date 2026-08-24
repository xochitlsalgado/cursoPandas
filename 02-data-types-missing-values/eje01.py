import pandas as pd

reviews = pd.read_csv("../input/wine-reviews/winemag-data-130k-v2.csv", index_col=0)

from learntools.core import binder; binder.bind(globals())
from learntools.pandas.data_types_and_missing_data import *
print("Setup complete.")

#What is the data type of the points column in the dataset?

#Your code
dtype = reviews.points.dtype

# Check your answer
#q1.check()

#correct