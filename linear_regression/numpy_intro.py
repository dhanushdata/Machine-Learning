import numpy as np

house_sizes = np.array([
    [500, 2],
    [750, 3],
    [1000, 3],
])

print("House sizes:", house_sizes)
print("Shape:", house_sizes.shape)
print("Dimensions:", house_sizes.ndim)
print("Total elements:", house_sizes.size)

print("Second row, first column:", house_sizes[1, 0])
print("First column:", house_sizes[:, 0])
print("Second column:", house_sizes[:, 1])