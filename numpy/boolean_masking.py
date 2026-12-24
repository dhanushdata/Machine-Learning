import numpy as np

prices = np.array([100, 200, 300, 400, 500])

# Basic boolean masking
print("Prices greater than 250:", prices[prices > 250])

# AND (&): Both conditions must be True
print("Prices between 200 and 500:",
      prices[(prices > 200) & (prices < 500)])

# OR (|): At least one condition must be True
print("Prices below 200 or above 400:",
      prices[(prices < 200) | (prices > 400)])

# NOT (~): Reverses True and False
condition = prices > 250
print("Reversed condition:", ~condition)

# Using NOT in boolean masking
print("Prices not greater than 250:", prices[~condition])