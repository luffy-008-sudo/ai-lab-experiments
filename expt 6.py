# Pandas Series and DataFrame
import pandas as pd

marks = pd.Series([85, 91, 78, 88, 95], index=["A", "B", "C", "D", "E"])
print("--- Pandas Series ---")
print(marks)

data = {
    "RollNo": [101, 102, 103, 104, 105],
    "Name": ["Anitha", "Bala", "Chitra", "Dinesh", "Ezhil"],
    "Department": ["CSE", "CSE", "ECE", "CSE", "ECE"],
    "Mark": [85, 91, 78, 88, 95],
}
df = pd.DataFrame(data)

print("\n--- DataFrame ---")
print(df)

# Average mark
average_mark = round(df["Mark"].mean(), 2)
print("\nAverage Mark:", average_mark)

# Highest mark and student details
highest_mark = df["Mark"].max()
top_students = df[df["Mark"] == highest_mark]
print(f"\nHighest Mark: {highest_mark}")
print(top_students[["RollNo", "Name", "Department", "Mark"]])

# Lowest mark and student details
lowest_mark = df["Mark"].min()
lowest_students = df[df["Mark"] == lowest_mark]
print(f"\nLowest Mark: {lowest_mark}")
print(lowest_students[["RollNo", "Name", "Department", "Mark"]])

# Students scoring above 85
print("\nStudents scoring above 85:")
print(df[df["Mark"] > 85])