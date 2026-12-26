import pandas as pd

houses = pd.read_csv("pandas/houses.csv")

# Display first 3 rows
print("First 3 rows:")
print(houses.head(3))

# Display last 2 rows
print("\nLast 2 rows:")
print(houses.tail(2))

# Display number of rows and columns
print("\nShape:")
print(houses.shape)

# Display column names
print("\nColumns:")
print(houses.columns)

# dataframe of house.csv
print("\nDataframe:")

df = pd.DataFrame(houses)
print(df)