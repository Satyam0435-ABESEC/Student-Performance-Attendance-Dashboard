
import pandas as pd
from pathlib import Path

base_dir = Path(__file__).resolve().parent.parent

# Load datasets
marks = pd.read_csv(base_dir / "data/raw/student_marks.csv")
attendance = pd.read_csv(base_dir / "data/raw/student_attendance.csv")

# Merge datasets
df = pd.merge(marks, attendance, on="Student_ID")

# Check missing and duplicate records
print("Missing values:\n", df.isnull().sum())
print("Duplicate records:", df.duplicated().sum())

# Calculate total and average marks
subjects = ["Math_Marks", "Science_Marks",
            "English_Marks", "Computer_Marks"]

df["Total_Marks"] = df[subjects].sum(axis=1)
df["Average_Marks"] = df[subjects].mean(axis=1)

# Calculate attendance percentage
df["Attendance_Percentage"] = (
    df["Classes_Attended"] / df["Total_Classes"]
) * 100

# Calculate grades
def calculate_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    elif avg >= 40:
        return "E"
    return "F"

df["Grade"] = df["Average_Marks"].apply(calculate_grade)

# Save processed dataset
output = base_dir / "data/processed/merged_student_data.csv"
df.to_csv(output, index=False)

print("\nData cleaning completed!")
print("Total students:", len(df))
print("Processed file saved:", output)
