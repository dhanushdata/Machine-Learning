import pandas as pd

houses = pd.read_csv("pandas/houses.csv")

# AND (&)
# Both conditions must be True

and_result = houses[
    (houses["Price"] >= 30) &
    (houses["Bedrooms"] >= 3)
]

print("AND result:")
print(and_result)


# OR (|)
# At least one condition must be True

or_result = houses[
    (houses["Price"] > 40) |
    (houses["Bedrooms"] == 2)
]

print("\nOR result:")
print(or_result)