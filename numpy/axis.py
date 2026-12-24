import numpy as np

A = np.array([
    [1, 2, 3],
    [4, 5, 6],
])

print("Original array:")
print(A)

# axis=0: column-wise operation
print("\nSum along axis=0:")
print(np.sum(A, axis=0))

# axis=1: row-wise operation
print("\nSum along axis=1:")
print(np.sum(A, axis=1))

# Mean along columns
print("\nMean along axis=0:")
print(np.mean(A, axis=0))

# Mean along rows
print("\nMean along axis=1:")
print(np.mean(A, axis=1))