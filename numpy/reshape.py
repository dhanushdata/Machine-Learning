import numpy as np

# 1. Creating a 1D array
data = np.array([10, 20, 30, 40, 50, 60])

print("Original array:", data)
print("Original shape:", data.shape)


# 2. Reshaping into 2D array
reshaped_data = data.reshape(2, 3)

print("\nReshaped array:")
print(reshaped_data)

print("Reshaped shape:", reshaped_data.shape)
print("Dimensions:", reshaped_data.ndim)


# 3. Reshaping with different dimensions
another_shape = data.reshape(3, 2)

print("\nAnother arrangement:")
print(another_shape)


# 4. Using -1 for automatic dimension calculation
automatic_shape = data.reshape(2, -1)

print("\nAutomatic reshaping:")
print(automatic_shape)
print("Shape:", automatic_shape.shape)


# 5. Original array remains unchanged
print("\nOriginal array:", data)
print("Original shape:", data.shape)


# 6. Preparing data for Scikit-learn
house_sizes = np.array([500, 750, 1000, 1200])

X = house_sizes.reshape(4, 1)

print("\nHouse sizes:")
print(X)
print("Feature shape:", X.shape)