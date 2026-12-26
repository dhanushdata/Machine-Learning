import pandas as pd

house_data = pd.read_csv("pandas/houses.csv")

sizes = house_data["Size"]
print(sizes)

# two columns

two_columns = house_data[["Size", "Bedrooms"]]
print(two_columns)

column_name = ["Size", "Price"]
sel_col = house_data[column_name]
print(sel_col)