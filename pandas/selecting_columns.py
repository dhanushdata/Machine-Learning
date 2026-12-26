import pandas as pd

# Read the house-price dataset
houses = pd.read_csv("pandas/houses.csv")

# 1. Select one column → Series
sizes = houses["Size"]

print("One column:")
print(sizes)

# 2. Select two columns → DataFrame
two_columns = houses[["Size", "Price"]]

print("\nTwo columns:")
print(two_columns)

# 3. Select three columns → DataFrame
three_columns = houses[["Size", "Bedrooms", "Price"]]

print("\nThree columns:")
print(three_columns)

# 4. Store column names in a Python list
column_names = ["Size", "Price"]

selected_data = houses[column_names]

print("\nUsing a column-name list:")
print(selected_data)