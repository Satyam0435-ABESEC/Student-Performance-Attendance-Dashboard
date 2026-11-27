
import pandas as pd
import random
from pathlib import Path

random.seed(42)

base_dir = Path(__file__).resolve().parent.parent

students = [
    "Aarav Sharma", "Aditi Verma", "Arjun Singh", "Ananya Gupta",
    "Vihaan Patel", "Diya Mehta", "Reyansh Kumar", "Isha Joshi",
    "Advait Mishra", "Saanvi Rao", "Kabir Shah", "Myra Kapoor",
    "Rohan Das", "Anika Malhotra", "Ishaan Jain", "Kiara Nair",
    "Dev Khanna", "Sara Khan", "Atharv Yadav", "Meera Iyer"
]

marks = []
attendance = []

for i, name in enumerate(students, start=1):
    sid = f"S{i:03d}"

    marks.append({
        "Student_ID": sid,
        "Student_Name": name,
        "Math_Marks": random.randint(35, 100),
        "Science_Marks": random.randint(35, 100),
        "English_Marks": random.randint(35, 100),
        "Computer_Marks": random.randint(35, 100)
    })

    total = 100
    attended = random.randint(50, 100)

    attendance.append({
        "Student_ID": sid,
        "Classes_Attended": attended,
        "Total_Classes": total
    })

pd.DataFrame(marks).to_csv(
    base_dir / "data/raw/student_marks.csv", index=False
)

pd.DataFrame(attendance).to_csv(
    base_dir / "data/raw/student_attendance.csv", index=False
)

print("Datasets created successfully!")
print("Total students:", len(students))
