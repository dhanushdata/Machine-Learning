import numpy as np

# Original 2D array
data = np.array([
    [10, 20],
    [30, 40]
])

print("Original array:")
print(data)


# 1. Using flatten()
flattened = data.flatten()

print("\nFlattened array:")
print(flattened)

# Modify flattened array
flattened[0] = 999

print("\nAfter modifying flattened:")
print(flattened)

print("\nOriginal array remains unchanged:")
print(data)


# 2. Using ravel()
raveled = data.ravel()

print("\nRaveled array:")
print(raveled)

# Modify raveled array
raveled[0] = 888

print("\nAfter modifying raveled:")
print(raveled)

print("\nOriginal array:")
print(data)