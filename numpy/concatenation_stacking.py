import numpy as np

# 1. Concatenation
dataset_1 = np.array([500, 750, 1000])
dataset_2 = np.array([1200, 1500, 1800])

combined = np.concatenate((dataset_1, dataset_2))

print("Concatenated:")
print(combined)


# 2. Vertical stacking
a = np.array([10, 20, 30])
b = np.array([40, 50, 60])

vertical = np.vstack((a, b))

print("\nVertical stacking:")
print(vertical)
print("Shape:", vertical.shape)


# 3. horizontal stacking
horizontal = np.hstack((a, b))

print("\nHorizontal stacking:")
print(horizontal)
print("Shape:", horizontal.shape)


# 4. Combining 2D arrays
first = np.array([
    [1, 2],
    [3, 4]
])

second = np.array([
    [5, 6],
    [7, 8]
])

print("\n2D vertical stacking:")
print(np.vstack((first, second)))

print("\n2D horizontal stacking:")
print(np.hstack((first, second)))