import pandas as pd

# 1. Series: one-dimensional labelled data
prices = pd.Series([20, 30, 40])

print("Series:")
print(prices)

# Access a Series value using its index
print("Second price:", prices[1])


# 2. DataFrame: two-dimensional tabular data
data = {
    "House": ["A", "B", "C"],
    "Size": [500, 750, 1000],
    "Price": [20, 30, 40]
}

houses = pd.DataFrame(data)

print("\nDataFrame:")
print(houses)

# Access individual columns
print("\nHouse sizes:")
print(houses["Size"])

print("\nHouse prices:")
print(houses["Price"])

# Check the DataFrame dimensions
print("\nShape:", houses.shape)