import pandas as pd
pd.set_option('display.max_rows', 5)
from learntools.core import binder; binder.bind(globals())
from learntools.pandas.creating_reading_and_writing import *
print("Setup complete.")

# Your code goes here. Create a dataframe matching the above diagram and assign it to the variable fruit_sales.
fruit_sales = pd.DataFrame({"Apples": [35, 41],
                               "Bananas": [21, 34]},
                              index=["2017 Sales", "2018 Sales"])

# Check your answer
#q2.check()
fruit_sales

"""Correct

	 Apples	Bananas
2017 Sales	35	21
2018 Sales	41	34
"""