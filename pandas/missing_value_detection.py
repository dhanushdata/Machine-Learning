import pandas as pd

houses = pd.DataFrame({
    "Size": [500, 750, 1000, 1250],
    "Bedrooms": [2, 3, None, 4],
    "Price": [20, None, 40, 50]
})

# 1. Identify missing values
print("Missing values:")
print(houses.isna())

# 2. Identify available values
print("\nAvailable values:")
print(houses.notna())

# 3. Count missing values per column
print("\nMissing values per column:")
print(houses.isna().sum())

# 4. Count all missing values
print("\nTotal missing values:")
print(houses.isna().sum().sum())

# 5. Check missing values in one column
print("\nMissing values in Price:")
print(houses["Price"].isna())

print(houses)