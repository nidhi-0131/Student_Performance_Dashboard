# KPI Definitions

The following Key Performance Indicators (KPIs) are used in the Student Performance and Attendance Dashboard.

| KPI | Definition |
|---|---|
| Total Students | Total number of students included in the selected dataset |
| Total Marks | Sum of marks obtained across all subjects |
| Maximum Marks | Sum of maximum possible marks |
| Academic Percentage | (Total Marks / Maximum Marks) × 100 |
| Average Percentage | Average academic percentage of selected students |
| Pass Percentage | (Number of Passed Students / Total Students) × 100 |
| Failed Students | Students who failed at least one subject |
| Grade Distribution | Number of students in each grade category |
| Average Subject Marks | Average marks obtained in a particular subject, excluding absent students |
| Attendance Percentage | (Classes Attended / Total Classes) × 100 |
| Low Attendance | Students whose attendance is below 75% |
| Student Rank | Position calculated using SQL RANK() based on total marks |

## Grading Rules

- Any subject below 40 or absent results in an overall F grade.
- A+: 90% and above
- A: 80%–89.99%
- B: 70%–79.99%
- C: 60%–69.99%
- D: 50%–59.99%
- F: Below 50%

## Attendance Threshold

Students with attendance below 75% are flagged for attendance monitoring.