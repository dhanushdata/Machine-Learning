import pandas as pd

data = pd.read_csv("pandas/houses.csv")

filter_not = data["Size"] < 750

result = ~filter_not

print(result)

dataframe_result = data[result]
print(dataframe_result)