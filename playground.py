import pandas as pd

data = pd.read_csv("pandas/houses.csv")

filter_using_isna = data["Price"].isna()
print(filter_using_isna)

using_notna = data["Price"].notna()
print(using_notna)