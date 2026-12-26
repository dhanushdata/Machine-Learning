import numpy as np
import pandas as pd


# 1. Creating a DataFrame using a dictionary

dictionary_data = {
    "Name": ["Arun", "Bala", "Chris"],
    "Age": [16, 17, 16]
}

df_dictionary = pd.DataFrame(dictionary_data)

print("DataFrame from Dictionary:")
print(df_dictionary)


# 2. Creating a DataFrame using a list of lists

list_data = [
    ["Arun", 16],
    ["Bala", 17],
    ["Chris", 16]
]

df_list = pd.DataFrame(
    list_data,
    columns=["Name", "Age"]
)

print("\nDataFrame from List of Lists:")
print(df_list)


# 3. Creating a DataFrame using a NumPy array

array_data = np.array([
    [500, 2],
    [750, 3],
    [1000, 4]
])

df_array = pd.DataFrame(
    array_data,
    columns=["Size", "Bedrooms"]
)

print("\nDataFrame from NumPy Array:")
print(df_array)