SELECT *
FROM students
ORDER BY student_id;

SELECT
    s.student_id,
    s.student_name,
    SUM(COALESCE(m.marks_obtained, 0)) AS total_marks,
    SUM(m.max_marks) AS maximum_marks,
    ROUND(
        SUM(COALESCE(m.marks_obtained, 0)) * 100.0
        / SUM(m.max_marks),
        2
    ) AS percentage

FROM students s

JOIN marks m
    ON s.student_id = m.student_id

GROUP BY
    s.student_id,
    s.student_name

ORDER BY total_marks DESC;

WITH student_results AS (

    SELECT
        s.student_id,
        s.student_name,

        SUM(COALESCE(m.marks_obtained, 0))
            AS total_marks,

        SUM(m.max_marks) AS maximum_marks,

        ROUND(
            SUM(COALESCE(m.marks_obtained, 0))
            * 100.0 / SUM(m.max_marks),
            2
        ) AS percentage,

        COUNT(*) FILTER (
            WHERE m.marks_obtained IS NULL
               OR m.marks_obtained < 40
        ) AS failed_subjects

    FROM students s

    JOIN marks m
        ON s.student_id = m.student_id

    GROUP BY
        s.student_id,
        s.student_name
)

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

ORDER BY total_marks DESC;

WITH student_totals AS (

    SELECT
        s.student_id,
        s.student_name,

        SUM(COALESCE(m.marks_obtained, 0))
            AS total_marks

    FROM students s

    JOIN marks m
        ON s.student_id = m.student_id

    GROUP BY
        s.student_id,
        s.student_name
)

SELECT
    student_id,
    student_name,
    total_marks,

    RANK() OVER (
        ORDER BY total_marks DESC
    ) AS student_rank

FROM student_totals

ORDER BY student_rank, student_id;

SELECT
    s.student_id,
    s.student_name,
    a.total_classes,
    a.classes_attended,

    ROUND(
        a.classes_attended * 100.0 /
        a.total_classes,
        2
    ) AS attendance_percentage

FROM students s

JOIN attendance a
    ON s.student_id = a.student_id

WHERE
    a.classes_attended * 100.0 /
    a.total_classes < 75

ORDER BY attendance_percentage ASC;

SELECT
    subject,

    COUNT(*) AS total_students,

    COUNT(marks_obtained) AS students_present,

    COUNT(*) FILTER (
        WHERE exam_status = 'ABSENT'
    ) AS absent_students,

    ROUND(
        AVG(marks_obtained),
        2
    ) AS average_present_marks,

    ROUND(
        AVG(COALESCE(marks_obtained, 0)),
        2
    ) AS average_marks_including_absence

FROM marks

GROUP BY subject

ORDER BY average_marks_including_absence DESC;

WITH student_results AS (

    SELECT
        s.student_id,

        SUM(COALESCE(m.marks_obtained, 0))
            AS total_marks,

        SUM(m.max_marks) AS maximum_marks,

        COUNT(*) FILTER (
            WHERE m.marks_obtained IS NULL
               OR m.marks_obtained < 40
        ) AS failed_subjects

    FROM students s

    JOIN marks m
        ON s.student_id = m.student_id

    GROUP BY s.student_id
)

SELECT

    COUNT(*) AS total_students,

    COUNT(*) FILTER (
        WHERE failed_subjects = 0
    ) AS passed_students,

    COUNT(*) FILTER (
        WHERE failed_subjects > 0
    ) AS failed_students,

    ROUND(
        COUNT(*) FILTER (
            WHERE failed_subjects = 0
        ) * 100.0 / COUNT(*),
        2
    ) AS pass_percentage,

    ROUND(
        AVG(total_marks * 100.0 / maximum_marks),
        2
    ) AS class_average_percentage

FROM student_results;

WITH student_results AS (

    SELECT
        s.student_id,

        SUM(COALESCE(m.marks_obtained, 0))
            AS total_marks,

        SUM(m.max_marks) AS maximum_marks,

        COUNT(*) FILTER (
            WHERE m.marks_obtained IS NULL
               OR m.marks_obtained < 40
        ) AS failed_subjects

    FROM students s

    JOIN marks m
        ON s.student_id = m.student_id

    GROUP BY s.student_id
),

graded_students AS (

    SELECT
        CASE
            WHEN failed_subjects > 0 THEN 'F'
            WHEN total_marks * 100.0 / maximum_marks >= 90 THEN 'A+'
            WHEN total_marks * 100.0 / maximum_marks >= 80 THEN 'A'
            WHEN total_marks * 100.0 / maximum_marks >= 70 THEN 'B'
            WHEN total_marks * 100.0 / maximum_marks >= 60 THEN 'C'
            WHEN total_marks * 100.0 / maximum_marks >= 50 THEN 'D'
            ELSE 'F'
        END AS grade

    FROM student_results
)

SELECT
    grade,
    COUNT(*) AS student_count

FROM graded_students

GROUP BY grade

ORDER BY
    CASE grade
        WHEN 'A+' THEN 1
        WHEN 'A' THEN 2
        WHEN 'B' THEN 3
        WHEN 'C' THEN 4
        WHEN 'D' THEN 5
        WHEN 'F' THEN 6
    END;

WITH student_performance AS (

    SELECT
        student_id,

        SUM(COALESCE(marks_obtained, 0))
            AS total_marks,

        SUM(max_marks) AS maximum_marks

    FROM marks

    GROUP BY student_id
)

SELECT
    s.student_id,
    s.student_name,

    ROUND(
        a.classes_attended * 100.0 /
        a.total_classes,
        2
    ) AS attendance_percentage,

    ROUND(
        p.total_marks * 100.0 /
        p.maximum_marks,
        2
    ) AS academic_percentage

FROM students s

JOIN attendance a
    ON s.student_id = a.student_id

JOIN student_performance p
    ON s.student_id = p.student_id

ORDER BY attendance_percentage DESC;

