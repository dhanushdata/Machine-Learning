import numpy as np

house_sizes = np.array([
    [500, 2],
    [750, 3],
    [1000, 3],
])

# Accessing rows
print("First row:", house_sizes[0])
print("Second row:", house_sizes[1])

# Accessing individual elements
print("Second row, first column:", house_sizes[1, 0])
print("Third row, second column:", house_sizes[2, 1])

# Accessing columns
print("House sizes:", house_sizes[:, 0])
print("Bedroom counts:", house_sizes[:, 1])