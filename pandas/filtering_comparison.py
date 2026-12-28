import pandas as pd

# Read the house-price dataset
houses = pd.read_csv("pandas/houses.csv")

# 1. Greater than (>)
print("Price greater than 30:")
print(houses[houses["Price"] > 30])

# 2. Less than (<)
print("\nPrice less than 40:")
print(houses[houses["Price"] < 40])

# 3. Greater than or equal to (>=)
print("\nPrice greater than or equal to 40:")
print(houses[houses["Price"] >= 40])

# 4. Less than or equal to (<=)
print("\nPrice less than or equal to 30:")
print(houses[houses["Price"] <= 30])

# 5. Equal to (==)
print("\nHouses with 3 bedrooms:")
print(houses[houses["Bedrooms"] == 3])

# 6. Not equal to (!=)
print("\nHouses without 3 bedrooms:")
print(houses[houses["Bedrooms"] != 3])

# 7. Store the Boolean condition separately
condition = houses["Price"] >= 40

print("\nBoolean condition:")
print(condition)

# Apply the Boolean condition
result = houses[condition]

print("\nFiltered DataFrame:")
print(result)