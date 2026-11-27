# Data Quality Report

## 1. Dataset Overview

The Student Performance and Attendance Dashboard uses three datasets:

| Dataset | Records | Description |
|---|---:|---|
| Students | 20 | Student details |
| Marks | 100 | Subject-wise examination records |
| Attendance | 20 | Student attendance details |

Each student has five subject-wise mark records.

## 2. Data Validation

The following checks were included during dataset preparation and database upload:

- Checked for duplicate student IDs.
- Checked for duplicate student-subject combinations.
- Verified that student IDs in marks and attendance match the student dataset.
- Checked that marks are within the permitted range.
- Checked that attendance does not exceed total classes.
- Verified that absent examination records are represented with NULL marks.
- Checked that the expected number of records was uploaded to Supabase.

## 3. Handling Missing and Absent Marks

Students who were absent from an examination have NULL values in the marks table.

For overall performance calculations:
- NULL marks are treated as zero when calculating total marks and percentage.
- An absent subject is counted as a failed subject.
- A student who fails even one subject receives an overall FAIL result.

This ensures that absence is not mistaken for a missing data-entry value.

## 4. Attendance Validation

Attendance percentage is calculated using:

Attendance Percentage = (Classes Attended / Total Classes) × 100

Students with attendance below 75% are identified as being below the attendance threshold.

## 5. Database Constraints

The Supabase database uses:
- Primary keys to identify records.
- Foreign keys to maintain relationships.
- Unique constraints to prevent duplicate student-subject records.
- Check constraints to validate marks, examination status and attendance values.

## 6. Conclusion

The dataset was validated before being uploaded to Supabase. Database constraints and SQL checks help maintain consistency across student, marks and attendance records. The processed data is used by the Streamlit dashboard for academic performance and attendance analysis.