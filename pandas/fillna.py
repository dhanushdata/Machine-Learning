import pandas as pd

students = pd.DataFrame({
    "Name": ["Arun", "Bala", "Chris", "David"],
    "Age": [16, None, 17, 16],
    "Marks": [80, 90, None, 70]
})

print("Original DataFrame:")
print(students)


# 1. Replace all missing values with 0
filled_all = students.fillna(0)

print("\nAll missing values replaced with 0:")
print(filled_all)


# 2. Fill missing values in a specific column
filled_marks = students.copy()

filled_marks["Marks"] = filled_marks["Marks"].fillna(0)

print("\nMissing Marks replaced with 0:")
print(filled_marks)


# 3. Calculate the mean of Marks
average_marks = students["Marks"].mean()

print("\nAverage Marks:")
print(average_marks)


# 4. Replace missing Marks with the mean
mean_filled = students.copy()

mean_filled["Marks"] = mean_filled["Marks"].fillna(average_marks)

print("\nMissing Marks replaced with mean:")
print(mean_filled)