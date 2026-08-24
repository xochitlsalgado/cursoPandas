import pandas as pd

reviews = pd.read_csv("../input/wine-reviews/winemag-data-130k-v2.csv", index_col=0)

from learntools.core import binder; binder.bind(globals())
from learntools.pandas.renaming_and_combining import *
print("Setup complete.")

#The Powerlifting Database dataset on Kaggle includes one CSV table for 
# powerlifting meets and a separate one for powerlifting competitors. 
# Run the cell below to load these datasets into dataframes:

powerlifting_meets = pd.read_csv("../input/powerlifting-database/meets.csv")
powerlifting_competitors = pd.read_csv("../input/powerlifting-database/openpowerlifting.csv")

#Both tables include references to a MeetID, a unique key for each meet (competition) included in the database. 
# Using this, generate a dataset combining the two tables into one.

powerlifting_combined = powerlifting_meets.set_index('MeetID').join(powerlifting_competitors.set_index('MeetID'))

# Check your answer
#q4.check()

#correct