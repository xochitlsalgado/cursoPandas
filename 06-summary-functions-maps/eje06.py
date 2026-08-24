import pandas as pd
pd.set_option("display.max_rows", 5)
reviews = pd.read_csv("../input/wine-reviews/winemag-data-130k-v2.csv", index_col=0)

from learntools.core import binder; binder.bind(globals())
from learntools.pandas.summary_functions_and_maps import *
print("Setup complete.")

reviews.head()

"""There are only so many words you can use when describing a bottle of wine. 
Is a wine more likely to be "tropical" or "fruity"? Create a Series descriptor_counts 
counting how many times each of these two words appears in the description column 
in the dataset. (For simplicity, let's ignore the capitalized versions of these words.)"""

n_trop = reviews.description.map(lambda desc: "tropical" in desc).sum()
n_fruity = reviews.description.map(lambda desc: "fruity" in desc).sum()

descriptor_counts = pd.Series([n_trop, n_fruity], index=['tropical', 'fruity'])

# Check your answer
#q6.check()

#corrrect