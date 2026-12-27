import pandas as pd

# Read the house-price dataset
houses = pd.read_csv("pandas/houses.csv")

# 1. loc - Select one row using its index label
print("One row using loc:")
print(houses.loc[1])

# 2. loc - Select multiple rows
print("\nMultiple rows using loc:")
print(houses.loc[[0, 2]])

# 3. loc - Keep the result as a DataFrame
print("\nOne row as a DataFrame:")
print(houses.loc[[1]])

# 4. iloc - Select one row using its position
print("\nOne row using iloc:")
print(houses.iloc[0])

# 5. iloc - Select multiple rows
print("\nMultiple rows using iloc:")
print(houses.iloc[[0, 2]])

# 6. iloc - Select one specific value
print("\nOne specific value:")
print(houses.iloc[0, 2])

# 7. iloc - Select multiple rows and columns
print("\nMultiple rows and columns:")
print(houses.iloc[[0, 2], [0, 2]])