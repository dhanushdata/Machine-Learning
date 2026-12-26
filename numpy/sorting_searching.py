import numpy as np

# 1. Sorting
prices = np.array([500, 200, 800, 300, 600])

print("Ascending:", np.sort(prices))
print("Descending:", np.sort(prices)[::-1])

# 2. Sorting indices
values = np.array([40, 10, 30, 20])

indices = np.argsort(values)

print("\nSorting indices:", indices)
print("Sorted values:", values[indices])

# 3. Unique values
ages = np.array([20, 25, 20, 30, 25, 35, 30])

print("\nUnique ages:", np.unique(ages))

# 4. Unique values with counts
unique_values, counts = np.unique(ages, return_counts=True)

print("Values:", unique_values)
print("Counts:", counts)