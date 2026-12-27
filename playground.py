import pandas as pd

df = pd.DataFrame({'A': [10, 20, 30]}, index=['x', 'y', 'z'])

print(df.loc['x'])    # works, returns the 'x' row
print(df)