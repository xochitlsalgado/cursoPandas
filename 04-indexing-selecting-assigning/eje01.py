import pandas as pd

reviews = pd.read_csv("../input/wine-reviews/winemag-data-130k-v2.csv", index_col=0)
pd.set_option("display.max_rows", 5)

from learntools.core import binder; binder.bind(globals())
from learntools.pandas.indexing_selecting_and_assigning import *
print("Setup complete.")

#Select the description column from reviews and assign the result to the variable desc.

# Your code here
desc = reviews['description']

# Check your answer
#q1.check()
desc

#correct