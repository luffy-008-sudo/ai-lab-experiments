# Experiment 8: Data Cleaning and EDA
# Using Pandas and Matplotlib
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Print every column of a table (wrapped to 80 characters)
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 80)

# Folder that contains this script (keep the CSV file in the same folder)
BASE_DIR = Path(__file__).resolve().parent

# Folder where every graph is also saved as a PNG image
GRAPH_DIR = BASE_DIR / "graphs"
GRAPH_DIR.mkdir(exist_ok=True)

# Read the student dataset into a DataFrame
df = pd.read_csv(BASE_DIR / "experiment_8_student_performance.csv")

# Display the first five records and the size of the dataset
print("----- ORIGINAL DATASET -----")
print(df.head())
print("\nDataset Shape:", df.shape)

# Count the missing values in each column and the duplicate rows
print("\n----- MISSING VALUES -----")
print(df.isnull().sum())
print("\nDuplicate Records:", df.duplicated().sum())

# Fill missing numerical values with the median of each column
num_cols = df.select_dtypes(include=np.number).columns
df[num_cols] = df[num_cols].fillna(df[num_cols].median())

# Fill missing text values with the most frequent value (mode)
cat_cols = df.select_dtypes(exclude=np.number).columns
df[cat_cols] = df[cat_cols].fillna(df[cat_cols].mode().iloc[0])

# Remove duplicate student records
df = df.drop_duplicates()

# Calculate the average of assignment and exam scores for each student
df["Average_Score"] = df[["Assignment_Score", "Exam_Score"]].mean(axis=1)

# Classify each student's performance using score ranges
df["Performance"] = pd.cut(df["Average_Score"], bins=[0, 50, 70, 85, 100],
                           labels=["Needs Improvement", "Average", "Good", "Excellent"])

# Display the cleaned dataset
print("\n----- CLEANED DATASET -----")
print(df)
print("\nCleaned Dataset Shape:", df.shape)

# Display statistical measures of the numerical columns
print("\n----- STATISTICAL SUMMARY -----")
print(df.describe().round(2))

# Calculate the average exam score of each department
dept_avg = df.groupby("Department")["Exam_Score"].mean().round(2)
print("\n----- DEPARTMENT-WISE AVERAGE -----")
print(dept_avg)

# Count the number of students in each performance category
perf_count = df["Performance"].value_counts()
print("\n----- PERFORMANCE DISTRIBUTION -----")
print(perf_count)

# Bar chart 1: department-wise average exam score
dept_avg.plot(kind="bar", color="skyblue", edgecolor="black", rot=0)
plt.title("Department-wise Average Exam Score")
plt.xlabel("Department")
plt.ylabel("Average Exam Score")
plt.tight_layout()
plt.savefig(GRAPH_DIR / "1_department_average.png")
plt.show()

# Bar chart 2: number of students in each performance category
perf_count.plot(kind="bar", color="orange", edgecolor="black", rot=15)
plt.title("Student Performance Distribution")
plt.xlabel("Performance Category")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.savefig(GRAPH_DIR / "2_performance_distribution.png")
plt.show()

print("\nData Cleaning and EDA Completed Successfully!")
