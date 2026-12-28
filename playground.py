import pandas as pd

data = pd.read_csv("pandas/houses.csv")

filter_price = data["Price"] > 30
result_fil_price = data[filter_price]

print(result_fil_price)