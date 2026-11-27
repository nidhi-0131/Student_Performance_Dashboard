
import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

students = pd.read_csv(DATA_DIR / "students.csv")
marks = pd.read_csv(DATA_DIR / "marks.csv")
attendance = pd.read_csv(DATA_DIR / "attendance.csv")

print("\n--- STUDENT DATA ---")
print(students.head())

print("\n--- MARKS DATA ---")
print(marks.head(10))

print("\n--- ATTENDANCE DATA ---")
print(attendance.head())

print("\n--- DATASET INFORMATION ---")
print("Students:", students.shape)
print("Marks:", marks.shape)
print("Attendance:", attendance.shape)

print("\n--- ABSENT STUDENTS ---")
print(marks[marks["exam_status"] == "ABSENT"])

print("\n--- LOW ATTENDANCE STUDENTS ---")

attendance["attendance_percentage"] = (
    attendance["classes_attended"] /
    attendance["total_classes"]
) * 100

print(
    attendance[
        attendance["attendance_percentage"] < 75
    ]
)