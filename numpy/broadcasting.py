import numpy as np

# 1. Broadcasting with a scalar
numbers = np.array([5, 10, 15, 20])

result = numbers * 2

print("Scalar broadcasting:")
print(result)


# 2. broadcasting with a 1D array
prices = np.array([
    [100, 200, 300],
    [400, 500, 600]
])

adjustments = np.array([10, 20, 30])

result = prices + adjustments

print("\n1D array broadcasting:")
print(result)


# 3. Broadcasting with a column array
a = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

b = np.array([
    [1],
    [2]
])

result = a + b

print("\nColumn broadcasting:")
print(result)


# 4. Checking array shapes
print("\nShape A:", a.shape)
print("Shape B:", b.shape)
print("Result shape:", result.shape)


# 5. incompatible shapes
x = np.array([10, 20, 30])
y = np.array([1, 2])

try:
    print(x + y)
except ValueError:
    print("\nCannot broadcast incompatible shapes!")