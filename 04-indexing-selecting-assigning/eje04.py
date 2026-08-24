import pandas as pd

reviews = pd.read_csv("../input/wine-reviews/winemag-data-130k-v2.csv", index_col=0)
pd.set_option("display.max_rows", 5)

from learntools.core import binder; binder.bind(globals())
from learntools.pandas.indexing_selecting_and_assigning import *
print("Setup complete.")
#Select the first 10 values from the description column in reviews, assigning the result to variable first_descriptions.

#Hint: format your output as a pandas Series.

first_descriptions = reviews['description'].iloc[:10]

# Check your answer
#q4.check()
first_descriptions

#correct