import pandas as pd

houses = pd.read_csv("pandas/houses.csv")

# Original condition
condition = houses["Price"] > 30

print("Original condition:")
print(condition)

# NOT (~) reverses Boolean values
not_condition = ~condition

print("\nReversed condition:")
print(not_condition)

# Filter rows using NOT
result = houses[not_condition]

print("\nFiltered houses:")
print(result)


# Equivalent condition
equivalent_result = houses[houses["Price"] <= 30]

print("\nUsing <= instead of NOT:")
print(equivalent_result)