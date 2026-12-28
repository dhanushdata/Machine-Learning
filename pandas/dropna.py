import pandas as pd

houses = pd.DataFrame({
    "Size": [500, 750, 1000, 1250],
    "Bedrooms": [2, 3, None, 4],
    "Price": [20, None, 40, 50]
})

print("Original DataFrame:")
print(houses)


# 1. Remove rows containing missing values
rows_removed = houses.dropna()

print("\nAfter removing rows:")
print(rows_removed)


# 2. Remove columns containing missing values
columns_removed = houses.dropna(axis=1)

print("\nAfter removing columns:")
print(columns_removed)


# 3. Keep rows with at least 2 non-missing values
threshold_result = houses.dropna(thresh=2)

print("\nUsing thresh=2:")
print(threshold_result)