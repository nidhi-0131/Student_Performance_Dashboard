
import pandas as pd
from pathlib import Path

# Project data directory
DATA_DIR = Path(__file__).resolve().parent.parent / "data"
DATA_DIR.mkdir(exist_ok=True)

# --------------------------------
# 1. STUDENT DETAILS
# --------------------------------

students = [
    ("S001", "Aarav Sharma"),
    ("S002", "Ananya Verma"),
    ("S003", "Rohan Gupta"),
    ("S004", "Ishita Singh"),
    ("S005", "Aditya Kumar"),
    ("S006", "Meera Joshi"),
    ("S007", "Karan Malhotra"),
    ("S008", "Diya Agarwal"),
    ("S009", "Arjun Mehta"),
    ("S010", "Sneha Mishra"),
    ("S011", "Rahul Yadav"),
    ("S012", "Priya Kapoor"),
    ("S013", "Vivek Tiwari"),
    ("S014", "Kavya Nair"),
    ("S015", "Manav Bansal"),
    ("S016", "Riya Saxena"),
    ("S017", "Dev Patel"),
    ("S018", "Pooja Chauhan"),
    ("S019", "Aman Khanna"),
    ("S020", "Simran Kaur")
]

students_df = pd.DataFrame(
    students,
    columns=["student_id", "student_name"]
)

students_df["department"] = "ECE"
students_df["semester"] = 3
students_df["section"] = "A"

# --------------------------------
# 2. STUDENT MARKS
# --------------------------------

subjects = [
    "Mathematics",
    "Physics",
    "Electronics",
    "Programming",
    "English"
]

marks_matrix = [
    [85, 78, 91, 88, 82],
    [85, 78, 91, 88, 82],  
    [76, 82, 79, 85, 80],
    [92, 88, 95, 90, 87],
    [68, 72, 65, 74, 70],
    [81, 79, 84, 86, 78],
    [55, 61, 58, 63, 60],
    [72, None, 75, 80, 77],  
    [89, 91, 87, 93, 90],
    [64, 67, 70, 65, 69],
    [48, 52, 45, 55, 50],
    [95, 94, 96, 92, 93],
    [73, 76, 71, 78, 75],
    [58, 62, 60, 65, 61],
    [83, 85, 80, 82, 86],
    [42, 46, 39, 51, 48],
    [77, 74, 80, 79, 76],
    [90, 87, 92, 89, 91],
    [35, 45, 42, 38, 50],
    [66, 69, 64, 71, 68]
]

student_ids = students_df["student_id"].tolist()

marks_records = []

for i, student_id in enumerate(student_ids):

    for j, subject in enumerate(subjects):

        score = marks_matrix[i][j]

        marks_records.append({
            "student_id": student_id,
            "subject": subject,
            "marks_obtained": score,
            "max_marks": 100,
            "exam_status": "ABSENT" if score is None else "PRESENT"
        })

marks_df = pd.DataFrame(marks_records)

# --------------------------------
# 3. ATTENDANCE RECORDS
# --------------------------------

attendance_data = [
    54, 48, 42, 57, 45,
    50, 40, 35, 56, 52,
    43, 58, 44, 46, 55,
    38, 51, 60, 41, 47
]

attendance_df = pd.DataFrame({
    "student_id": student_ids,
    "total_classes": [60] * 20,
    "classes_attended": attendance_data
})

# --------------------------------
# 4. SAVE CSV FILES
# --------------------------------

students_df.to_csv(
    DATA_DIR / "students.csv",
    index=False
)

marks_df.to_csv(
    DATA_DIR / "marks.csv",
    index=False
)

attendance_df.to_csv(
    DATA_DIR / "attendance.csv",
    index=False
)

# --------------------------------
# 5. BASIC VALIDATION
# --------------------------------

assert len(students_df) == 20
assert len(marks_df) == 100
assert len(attendance_df) == 20

assert students_df["student_id"].is_unique
assert attendance_df["student_id"].is_unique

assert set(marks_df["student_id"]) == set(student_ids)

assert marks_df.loc[
    marks_df["exam_status"] == "ABSENT",
    "marks_obtained"
].isna().all()

assert marks_df["marks_obtained"].dropna().between(0, 100).all()

assert attendance_df["classes_attended"].between(
    0, attendance_df["total_classes"]
).all()

print("DATASETS CREATED SUCCESSFULLY!")

print("\nStudents:", len(students_df))
print("Marks records:", len(marks_df))
print("Attendance records:", len(attendance_df))

print("\nAbsent examinations:",
      (marks_df["exam_status"] == "ABSENT").sum())

print("\nStudents with attendance below 75%:",
      (attendance_df["classes_attended"] /
       attendance_df["total_classes"] < 0.75).sum())

print("\nFiles saved in:", DATA_DIR)