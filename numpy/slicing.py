import numpy as np

house_sizes = np.array([
    [500, 2],
    [750, 3],
    [1000, 3],
])

# Selecting rows
print("First two rows:")
print(house_sizes[0:2])

# Selecting columns
print("First column:")
print(house_sizes[:, 0])

# Selecting a specific range of rows and columns
print("First two rows, first column:")
print(house_sizes[0:2, 0:1])

# Selecting second and third rows, second column
print("Second and third rows, second column:")
print(house_sizes[1:3, 1:2])