import numpy as np

# 1. Creating an array
numbers = np.array([10, 25, 40, 55, 70])

# 2. Conditional selection
result = np.where(numbers > 40, 1, 0)

print("Original array:", numbers)
print("Conditional result:", result)


# 3. Conditional selection with different values
prices = np.array([150000, 200000, 250000, 300000])

result = np.where(
    prices > 200000,
    "Expensive",
    "Affordable"
)

print("\nHouse prices:", prices)
print("Price categories:", result)


# 4. Conditional transformation
discounted_prices = np.where(
    prices > 200000,
    prices * 0.9,
    prices
)

print("\nOriginal prices:", prices)
print("Discounted prices:", discounted_prices)