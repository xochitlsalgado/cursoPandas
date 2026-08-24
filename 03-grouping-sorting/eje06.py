import pandas as pd

reviews = pd.read_csv("../input/wine-reviews/winemag-data-130k-v2.csv", index_col=0)
#pd.set_option("display.max_rows", 5)

from learntools.core import binder; binder.bind(globals())
from learntools.pandas.grouping_and_sorting import *
print("Setup complete.")

"""What combination of countries and varieties are most common? 
Create a Series whose index is a MultiIndexof {country, variety} pairs. 
For example, a pinot noir produced in the US should map to {"US", "Pinot Noir"}.
 Sort the values in the Series in descending order based on wine count."""

country_variety_counts = reviews.groupby(['country', 'variety']).size().sort_values(ascending=False)

# Check your answer
#q6.check()

#correct