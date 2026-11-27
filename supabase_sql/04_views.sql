
CREATE OR REPLACE VIEW public.student_performance_view AS

WITH student_results AS (

    SELECT
        s.student_id,
        s.student_name,
        s.department,
        s.semester,
        s.section,

        SUM(COALESCE(m.marks_obtained, 0))
            AS total_marks,

        SUM(m.max_marks) AS maximum_marks,

        ROUND(
            SUM(COALESCE(m.marks_obtained, 0))
            * 100.0 / SUM(m.max_marks),
            2
        ) AS percentage,

        COUNT(*) AS total_subjects,

        COUNT(m.marks_obtained) AS subjects_attempted,

        COUNT(*) FILTER (
            WHERE m.marks_obtained IS NULL
               OR m.marks_obtained < 40
        ) AS failed_subjects,

        COUNT(*) FILTER (
            WHERE m.exam_status = 'ABSENT'
        ) AS absent_subjects

    FROM public.students s

    JOIN public.marks m
        ON s.student_id = m.student_id

    GROUP BY
        s.student_id,
        s.student_name,
        s.department,
        s.semester,
        s.section
),

graded_students AS (

    SELECT
        *,

        CASE
            WHEN failed_subjects > 0 THEN 'F'
            WHEN percentage >= 90 THEN 'A+'
            WHEN percentage >= 80 THEN 'A'
            WHEN percentage >= 70 THEN 'B'
            WHEN percentage >= 60 THEN 'C'
            WHEN percentage >= 50 THEN 'D'
            ELSE 'F'
        END AS grade,

        CASE
            WHEN failed_subjects > 0 THEN 'FAIL'
            ELSE 'PASS'
        END AS result

    FROM student_results
)

SELECT
    *,

    RANK() OVER (
        ORDER BY total_marks DESC
    ) AS student_rank

FROM graded_students;


CREATE OR REPLACE VIEW public.subject_performance_view AS

SELECT
    subject,

    COUNT(*) AS total_students,

    COUNT(marks_obtained) AS students_present,

    COUNT(*) FILTER (
        WHERE exam_status = 'ABSENT'
    ) AS absent_students,

    ROUND(AVG(marks_obtained), 2)
        AS average_present_marks,

    ROUND(AVG(COALESCE(marks_obtained, 0)), 2)
        AS average_marks_including_absence,

    MAX(marks_obtained) AS highest_marks,

    MIN(marks_obtained) AS lowest_marks

FROM public.marks

GROUP BY subject;


CREATE OR REPLACE VIEW public.attendance_alert_view AS

SELECT
    s.student_id,
    s.student_name,
    s.department,
    s.semester,

    a.total_classes,
    a.classes_attended,

    ROUND(
        a.classes_attended * 100.0 /
        a.total_classes,
        2
    ) AS attendance_percentage,

    CASE
        WHEN a.classes_attended * 100.0 /
             a.total_classes < 75
        THEN 'BELOW THRESHOLD'
        ELSE 'ELIGIBLE'
    END AS attendance_status

FROM public.students s

JOIN public.attendance a
    ON s.student_id = a.student_id;

SELECT * FROM student_performance_view
ORDER BY student_rank;

SELECT * FROM subject_performance_view;

SELECT * FROM attendance_alert_view
WHERE attendance_status = 'BELOW THRESHOLD';

-- Check student count
SELECT COUNT(*) FROM students;

-- Check marks count
SELECT COUNT(*) FROM marks;

-- Check attendance count
SELECT COUNT(*) FROM attendance;

-- Check student performance view
SELECT COUNT(*) FROM student_performance_view;

-- Check tied ranks
SELECT
    student_id,
    student_name,
    total_marks,
    student_rank
FROM student_performance_view
WHERE student_rank = 1;

-- Check low attendance
SELECT *
FROM attendance_alert_view
WHERE attendance_percentage < 75;