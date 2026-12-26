
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os


# 1. Load Dataset

df = pd.read_csv("students.csv")

print("ORIGINAL DATASET")
print(df)

print("\nDataset Shape:", df.shape)

# 2. Dataset Information

print("\nDATASET INFORMATION")
df.info()

print("\nSTATISTICAL SUMMARY")
print(df.describe())

# 3. Check Missing Values

print("\nMISSING VALUES")
print(df.isnull().sum())

# 4. Check Duplicate Records

print("\nDUPLICATE RECORDS:", df.duplicated().sum())

# Remove duplicates
df = df.drop_duplicates()

# 5. Handle Missing Values

score_columns = ["Python", "Java", "SQL"]

# Fill missing subject scores using mean
for col in score_columns:
    df[col] = df[col].fillna(df[col].mean())

# Fill missing attendance using median
df["Attendance"] = df["Attendance"].fillna(
    df["Attendance"].median()
)

print("\nMISSING VALUES AFTER CLEANING")
print(df.isnull().sum())

# 6. Statistical Analysis

print("\nMEAN SCORES")
print(df[score_columns].mean())

print("\nMEDIAN SCORES")
print(df[score_columns].median())

print("\nSTANDARD DEVIATION")
print(df[score_columns].std())

print("\nSKEWNESS")
print(df[score_columns].skew())

print("\nKURTOSIS")
print(df[score_columns].kurtosis())

# 7. Average Score

df["Average_Score"] = df[score_columns].mean(axis=1)

print("\nSTUDENT AVERAGE SCORES")
print(df[["Name", "Average_Score"]])

# 8. Find Top Performing Student

top_student = df.loc[df["Average_Score"].idxmax()]

print("\nTOP PERFORMING STUDENT")
print(top_student[["Name", "Average_Score"]])

# 9. Correlation Analysis

correlation = df[
    ["Python", "Java", "SQL", "Attendance"]
].corr()

print("\nCORRELATION MATRIX")
print(correlation)

# 10. Create Charts Folder

os.makedirs("charts", exist_ok=True)

# 11. Subject-wise Average

subject_average = df[score_columns].mean()

plt.figure(figsize=(7, 5))
subject_average.plot(kind="bar")

plt.title("Subject-wise Average Scores")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.tight_layout()
plt.savefig("charts/subject_average.png")
plt.show()

# 12. Student Performance

plt.figure(figsize=(9, 5))

sns.barplot(
    data=df,
    x="Name",
    y="Average_Score"
)

plt.title("Student-wise Average Performance")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/student_performance.png")
plt.show()

# 13. Correlation Heatmap

plt.figure(figsize=(7, 5))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Student Performance Correlation")
plt.tight_layout()
plt.savefig("charts/correlation_heatmap.png")
plt.show()

# 14. Attendance vs Average Score

plt.figure(figsize=(7, 5))

sns.scatterplot(
    data=df,
    x="Attendance",
    y="Average_Score"
)

plt.title("Attendance vs Student Performance")
plt.tight_layout()
plt.savefig("charts/attendance_vs_score.png")
plt.show()


# 15. Save Cleaned Dataset


df.to_csv("students_cleaned.csv", index=False)

print("\nCleaned dataset saved successfully!")
