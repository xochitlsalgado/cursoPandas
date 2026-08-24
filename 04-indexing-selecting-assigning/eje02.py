import pandas as pd

reviews = pd.read_csv("../input/wine-reviews/winemag-data-130k-v2.csv", index_col=0)
pd.set_option("display.max_rows", 5)

from learntools.core import binder; binder.bind(globals())
from learntools.pandas.indexing_selecting_and_assigning import *
print("Setup complete.")


#Select the first value from the description column of reviews, assigning it to variable first_description.
first_description = reviews['description'].iloc[0]

# Check your answer
#q2.check()
first_description

#correct