import pandas as pd
pd.set_option('display.max_rows', 5)
from learntools.core import binder; binder.bind(globals())
from learntools.pandas.creating_reading_and_writing import *
print("Setup complete.")

#Run the cell below to create and display a DataFrame called animals:
animals = pd.DataFrame({'Cows': [12, 20], 'Goats': [22, 19]}, index=['Year 1', 'Year 2'])
animals

#In the cell below, write code to save this DataFrame to disk as a csv file with the name cows_and_goats.csv.

# Your code goes here
animals.to_csv('cows_and_goats.csv')
# Check your answer
#q5.check()

#correct