
import pandas as pd
import json

from pathlib import Path
from dotenv import load_dotenv
from supabase import create_client
import os


# ==========================================
# 1. LOAD ENVIRONMENT VARIABLES
# ==========================================

PROJECT_DIR = Path(__file__).resolve().parent.parent

load_dotenv(PROJECT_DIR / ".env")

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError(
        "Supabase URL or API key is missing in .env"
    )


# ==========================================
# 2. CONNECT TO SUPABASE
# ==========================================

supabase = create_client(
    SUPABASE_URL,
    SUPABASE_KEY
)

print("Connected to Supabase successfully!")


# ==========================================
# 3. LOAD CSV FILES
# ==========================================

DATA_DIR = PROJECT_DIR / "data"
PROCESSED_DIR = DATA_DIR / "processed"

students = pd.read_csv(
    DATA_DIR / "students.csv"
)

marks = pd.read_csv(
    PROCESSED_DIR / "marks_clean.csv"
)

attendance = pd.read_csv(
    PROCESSED_DIR / "attendance_clean.csv"
)

print("\nCSV files loaded successfully!")


# ==========================================
# 4. SELECT DATABASE COLUMNS
# ==========================================

students = students[
    [
        "student_id",
        "student_name",
        "department",
        "semester",
        "section"
    ]
]

marks = marks[
    [
        "student_id",
        "subject",
        "marks_obtained",
        "max_marks",
        "exam_status"
    ]
]

attendance = attendance[
    [
        "student_id",
        "total_classes",
        "classes_attended"
    ]
]


# ==========================================
# 5. VALIDATE DATA
# ==========================================

assert len(students) == 20
assert len(marks) == 100
assert len(attendance) == 20

assert students["student_id"].is_unique
assert attendance["student_id"].is_unique

assert not marks.duplicated(
    subset=["student_id", "subject"]
).any()

assert set(students["student_id"]) == set(
    marks["student_id"]
)

assert set(students["student_id"]) == set(
    attendance["student_id"]
)

print("\nData validation successful!")


# ==========================================
# 6. CONVERT DATAFRAMES TO JSON RECORDS
# ==========================================

def convert_to_records(df):

    # Convert NaN values into JSON null
    records = json.loads(
        df.to_json(orient="records")
    )

    return records


student_records = convert_to_records(students)
marks_records = convert_to_records(marks)
attendance_records = convert_to_records(attendance)


# ==========================================
# 7. CHECK WHETHER TABLES ARE EMPTY
# ==========================================

tables = ["students", "marks", "attendance"]

for table in tables:

    response = (
        supabase.table(table)
        .select("*")
        .limit(1)
        .execute()
    )

    if response.data:
        raise RuntimeError(
            f"Table '{table}' already contains data. "
            "Check it before uploading again."
        )


# ==========================================
# 8. UPLOAD DATA IN BATCHES
# ==========================================

def upload_records(table_name, records):

    batch_size = 100

    for start in range(0, len(records), batch_size):

        batch = records[
            start:start + batch_size
        ]

        response = (
            supabase.table(table_name)
            .insert(batch)
            .execute()
        )

        print(
            f"Uploaded {len(response.data)} records "
            f"to {table_name}"
        )


# Students must be uploaded first because
# marks and attendance reference student_id.

upload_records("students", student_records)

upload_records("marks", marks_records)

upload_records("attendance", attendance_records)


# ==========================================
# 9. VERIFY DATABASE RECORD COUNTS
# ==========================================

print("\nDATABASE VERIFICATION")

for table_name, expected in [
    ("students", 20),
    ("marks", 100),
    ("attendance", 20)
]:

    response = (
        supabase.table(table_name)
        .select("*")
        .execute()
    )

    actual = len(response.data)

    print(
        f"{table_name}: {actual} records"
    )

    assert actual == expected, (
        f"Record count mismatch in {table_name}"
    )


print("\nALL DATA UPLOADED SUCCESSFULLY!")