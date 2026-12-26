import pandas as pd

# Read the house-price dataset
houses = pd.read_csv("pandas/houses.csv")


# 1. info() - Understand dataset structure
print("Dataset Information:")
houses.info()


# 2. describe() - Get statistical summary
print("\nStatistical Summary:")
print(houses.describe())