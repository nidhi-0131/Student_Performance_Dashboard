import streamlit as st
import pandas as pd
import plotly.express as px

from database import fetch_data


# =========================================
# PAGE CONFIGURATION
# =========================================

st.set_page_config(
    page_title="Student Performance Dashboard",
    layout="wide"
)

# =========================================
# CUSTOM STYLING
# =========================================

st.markdown("""
<style>
    /* Theme-aware KPI cards */
    div[data-testid="stMetric"] {
        background-color: var(--secondary-background-color);
        color: var(--text-color);
        border: 1px solid rgba(128, 128, 128, 0.25);
        padding: 18px;
        border-radius: 12px;
    }

    /* Make all KPI text readable in both themes */
    div[data-testid="stMetric"] * {
        color: var(--text-color) !important;
    }

    /* Smooth rounded chart containers */
    div[data-testid="stPlotlyChart"] {
        border-radius: 12px;
    }
</style>
""", unsafe_allow_html=True)


# =========================================
# LOAD DATA FROM SUPABASE
# =========================================

@st.cache_data(ttl=60)
def load_dashboard_data():

    students = pd.DataFrame(
        fetch_data("student_performance_view")
    )

    subjects = pd.DataFrame(
        fetch_data("subject_performance_view")
    )

    attendance = pd.DataFrame(
        fetch_data("attendance_alert_view")
    )

    marks = pd.DataFrame(
        fetch_data("marks")
    )

    return students, subjects, attendance, marks


st.title("Student Performance Dashboard")

st.caption(
    "An interactive overview of academic performance "
    "and student attendance."
)

try:
    students, subjects, attendance, marks = load_dashboard_data()

except Exception as e:
    st.error(f"Unable to load dashboard data: {e}")
    st.stop()


# =========================================
# CHECK DATA
# =========================================

if students.empty:
    st.warning("No student records found in Supabase.")
    st.stop()


# Convert numeric columns

numeric_columns = [
    "total_marks",
    "maximum_marks",
    "percentage",
    "failed_subjects",
    "student_rank"
]

for column in numeric_columns:
    if column in students.columns:
        students[column] = pd.to_numeric(
            students[column], errors="coerce"
        )

if not attendance.empty:
    attendance["attendance_percentage"] = pd.to_numeric(
        attendance["attendance_percentage"],
        errors="coerce"
    )

if not marks.empty:
    marks["marks_obtained"] = pd.to_numeric(
        marks["marks_obtained"], errors="coerce"
    )

    marks["max_marks"] = pd.to_numeric(
        marks["max_marks"], errors="coerce"
    )


# =========================================
# SIDEBAR FILTERS
# =========================================

st.sidebar.title("Dashboard Filters")

departments = sorted(
    students["department"].dropna().unique().tolist()
)

selected_department = st.sidebar.selectbox(
    "Department",
    ["All"] + departments
)

semesters = sorted(
    students["semester"].dropna().unique().tolist()
)

selected_semester = st.sidebar.selectbox(
    "Semester",
    ["All"] + semesters
)

sections = sorted(
    students["section"].dropna().unique().tolist()
)

selected_section = st.sidebar.selectbox(
    "Section",
    ["All"] + sections
)


# Apply filters

filtered_students = students.copy()

if selected_department != "All":
    filtered_students = filtered_students[
        filtered_students["department"] == selected_department
    ]

if selected_semester != "All":
    filtered_students = filtered_students[
        filtered_students["semester"] == selected_semester
    ]

if selected_section != "All":
    filtered_students = filtered_students[
        filtered_students["section"] == selected_section
    ]


# Keep only the selected students in other datasets

selected_ids = filtered_students["student_id"].tolist()

filtered_attendance = attendance[
    attendance["student_id"].isin(selected_ids)
].copy()

filtered_marks = marks[
    marks["student_id"].isin(selected_ids)
].copy()


if filtered_students.empty:
    st.warning("No students match the selected filters.")
    st.stop()


# =========================================
# SECTION 1: KEY PERFORMANCE INDICATORS
# =========================================

st.header("Overall Performance")

total_students = len(filtered_students)

passed_students = (
    filtered_students["result"] == "PASS"
).sum()

failed_students = (
    filtered_students["result"] == "FAIL"
).sum()

average_percentage = filtered_students["percentage"].mean()

pass_percentage = (
    passed_students / total_students * 100
    if total_students > 0 else 0
)

low_attendance = (
    filtered_attendance["attendance_percentage"] < 75
).sum() if not filtered_attendance.empty else 0


col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Students",
    total_students
)

col2.metric(
    "Average Percentage",
    f"{average_percentage:.2f}%"
)

col3.metric(
    "Pass Percentage",
    f"{pass_percentage:.2f}%"
)

col4.metric(
    "Low Attendance",
    int(low_attendance)
)


st.divider()


# =========================================
# SECTION 2: PASS/FAIL AND GRADE DISTRIBUTION
# =========================================

st.header("Academic Results")

left, right = st.columns(2)

with left:

    st.subheader("Pass vs Fail")

    result_data = pd.DataFrame({
        "Result": ["PASS", "FAIL"],
        "Students": [passed_students, failed_students]
    })

    fig_result = px.pie(
        result_data,
        names="Result",
        values="Students",
        hole=0.55,
        title="Student Result Distribution"
    )

    st.plotly_chart(
        fig_result,
        use_container_width=True
    )


with right:

    st.subheader("Grade Distribution")

    grade_order = ["A+", "A", "B", "C", "D", "F"]

    grade_data = (
        filtered_students["grade"]
        .value_counts()
        .reindex(grade_order, fill_value=0)
        .reset_index()
    )

    grade_data.columns = ["Grade", "Students"]

    fig_grade = px.bar(
        grade_data,
        x="Grade",
        y="Students",
        category_orders={"Grade": grade_order},
        title="Number of Students in Each Grade",
        text="Students"
    )

    st.plotly_chart(
        fig_grade,
        use_container_width=True
    )


st.divider()


# =========================================
# SECTION 3: SUBJECT-WISE PERFORMANCE
# =========================================

st.header("Subject-wise Performance")

if not filtered_marks.empty:

    subject_data = (
        filtered_marks
        .groupby("subject")
        .agg(
            total_students=("student_id", "count"),
            average_marks=("marks_obtained", "mean")
        )
        .reset_index()
    )

    subject_data["average_marks"] = (
        subject_data["average_marks"].round(2)
    )

    fig_subject = px.bar(
        subject_data,
        x="subject",
        y="average_marks",
        text="average_marks",
        title="Average Marks Across Subjects",
        labels={
            "subject": "Subject",
            "average_marks": "Average Marks"
        }
    )

    st.plotly_chart(
        fig_subject,
        use_container_width=True
    )

    st.dataframe(
        subject_data,
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("No marks records available for this selection.")


st.divider()


# =========================================
# SECTION 4: ATTENDANCE ANALYSIS
# =========================================

st.header("Attendance Analysis")

if not filtered_attendance.empty:

    average_attendance = (
        filtered_attendance["attendance_percentage"].mean()
    )

    col1, col2 = st.columns(2)

    col1.metric(
        "Average Attendance",
        f"{average_attendance:.2f}%"
    )

    col2.metric(
        "Students Below 75%",
        int(low_attendance)
    )

    attendance_chart = px.histogram(
        filtered_attendance,
        x="attendance_percentage",
        nbins=10,
        title="Distribution of Student Attendance",
        labels={
            "attendance_percentage": "Attendance Percentage"
        }
    )

    attendance_chart.add_vline(
        x=75,
        line_dash="dash",
        annotation_text="75% Threshold"
    )

    st.plotly_chart(
        attendance_chart,
        use_container_width=True
    )

    st.subheader("Students with Low Attendance")

    low_attendance_data = filtered_attendance[
        filtered_attendance["attendance_percentage"] < 75
    ].sort_values("attendance_percentage")

    st.dataframe(
        low_attendance_data,
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("No attendance records available.")


st.divider()


# =========================================
# SECTION 5: STUDENT PERFORMANCE TABLE
# =========================================

st.header("Student Performance Records")

display_columns = [
    "student_id",
    "student_name",
    "total_marks",
    "percentage",
    "grade",
    "result",
    "student_rank"
]

display_columns = [
    column for column in display_columns
    if column in filtered_students.columns
]

st.dataframe(
    filtered_students[display_columns].sort_values(
        "student_rank"
    ),
    use_container_width=True,
    hide_index=True
)


st.divider()


# =========================================
# SECTION 6: INDIVIDUAL STUDENT PROFILE
# =========================================

st.header("Individual Student Analysis")

student_options = filtered_students[
    ["student_id", "student_name"]
].drop_duplicates()

selected_student_id = st.selectbox(
    "Select a student",
    student_options["student_id"].tolist(),
    format_func=lambda sid: (
        student_options.loc[
            student_options["student_id"] == sid,
            "student_name"
        ].iloc[0] + f" ({sid})"
    )
)

student = filtered_students[
    filtered_students["student_id"] == selected_student_id
].iloc[0]

st.subheader(student["student_name"])

col1, col2, col3 = st.columns(3)

col1.metric(
    "Percentage",
    f"{student['percentage']:.2f}%"
)

col2.metric(
    "Grade",
    student["grade"]
)

col3.metric(
    "Rank",
    int(student["student_rank"])
)


student_marks = filtered_marks[
    filtered_marks["student_id"] == selected_student_id
].copy()

if not student_marks.empty:

    st.subheader("Subject-wise Marks")

    student_marks["display_marks"] = (
        student_marks["marks_obtained"].fillna(0)
    )

    student_chart = px.bar(
        student_marks,
        x="subject",
        y="display_marks",
        title="Marks Obtained by Subject",
        labels={
            "subject": "Subject",
            "display_marks": "Marks"
        }
    )

    student_chart.update_yaxes(rangemode="tozero")

    st.plotly_chart(
        student_chart,
        use_container_width=True
    )

    st.dataframe(
        student_marks[
            [
                "subject",
                "marks_obtained",
                "max_marks",
                "exam_status"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("No subject-wise marks found for this student.")


# =========================================
# FOOTER
# =========================================

st.divider()

st.caption(
    "Student Performance and Attendance Dashboard | "
    "Built using Python, Streamlit, Plotly and Supabase"
)