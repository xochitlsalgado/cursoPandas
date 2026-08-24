import pandas as pd

reviews = pd.read_csv("../input/wine-reviews/winemag-data-130k-v2.csv", index_col=0)

from learntools.core import binder; binder.bind(globals())
from learntools.pandas.data_types_and_missing_data import *
print("Setup complete.")

#Create a Series from entries in the points column, but convert the entries to strings. Hint: strings are str in native Python.
#Your code
point_strings = reviews.points.astype(str)

# Check your answer
#q2.check()

#correct