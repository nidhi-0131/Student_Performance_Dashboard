
-- =========================================
-- STUDENT PERFORMANCE DASHBOARD
-- PHASE 7: PL/pgSQL GRADE FUNCTION
-- =========================================

CREATE OR REPLACE FUNCTION public.calculate_student_grade(
    p_student_id VARCHAR DEFAULT NULL 
)
RETURNS TABLE (
    student_id VARCHAR,
    student_name VARCHAR,
    total_marks NUMERIC,
    maximum_marks NUMERIC,
    percentage NUMERIC,
    failed_subjects BIGINT,
    grade TEXT,
    result TEXT
)
LANGUAGE plpgsql
AS $$
BEGIN

    RETURN QUERY

    WITH student_results AS (

        SELECT
            s.student_id,
            s.student_name,

            SUM(COALESCE(m.marks_obtained, 0))
                AS total_marks,

            SUM(m.max_marks)
                AS maximum_marks,

            ROUND(
                SUM(COALESCE(m.marks_obtained, 0))
                * 100.0 / SUM(m.max_marks),
                2
            ) AS percentage,

            COUNT(*) FILTER (
                WHERE m.marks_obtained IS NULL
                   OR m.marks_obtained < 40
            ) AS failed_subjects

        FROM public.students s

        JOIN public.marks m
            ON s.student_id = m.student_id

        WHERE
            p_student_id IS NULL
            OR s.student_id = p_student_id

        GROUP BY
            s.student_id,
            s.student_name
    )

    SELECT
        sr.student_id,
        sr.student_name,
        sr.total_marks,
        sr.maximum_marks,
        sr.percentage,
        sr.failed_subjects,

        CASE
            WHEN sr.failed_subjects > 0 THEN 'F'
            WHEN sr.percentage >= 90 THEN 'A+'
            WHEN sr.percentage >= 80 THEN 'A'
            WHEN sr.percentage >= 70 THEN 'B'
            WHEN sr.percentage >= 60 THEN 'C'
            WHEN sr.percentage >= 50 THEN 'D'
            ELSE 'F'
        END AS grade,

        CASE
            WHEN sr.failed_subjects > 0 THEN 'FAIL'
            ELSE 'PASS'
        END AS result

    FROM student_results sr;

END;
$$;