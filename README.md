# Student Performance and Attendance Dashboard

An interactive data analytics project built to analyse student academic performance and attendance using Python, Supabase and Streamlit.

## Project Overview

The Student Performance and Attendance Dashboard provides a consolidated view of student examination results, subject-wise performance and attendance records.

It helps identify students who may require academic support or attendance monitoring through interactive visualisations and analytical reports.

## Objectives

- Analyse student academic performance.
- Calculate grades and pass/fail results.
- Identify students with attendance below 75%.
- Compare subject-wise performance.
- Present insights through an interactive dashboard.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning and manipulation |
| PostgreSQL (Supabase) | Database management |
| PL/pgSQL | Grade calculation function |
| Streamlit | Dashboard development |
| Plotly | Interactive visualisations |
| Git and GitHub | Version control |

## Project Features

- Student performance analysis.
- Automatic grade and pass/fail calculation.
- Student ranking using SQL window functions.
- Subject-wise performance comparison.
- Attendance monitoring and alerts.
- Interactive department, semester and section filters.
- Individual student performance profiles.
- Data quality validation and analytical insights.

## Database Structure

The project uses three relational tables:

1. **Students** – stores student information.
2. **Marks** – stores subject-wise examination records.
3. **Attendance** – stores attendance information.

The database also includes reusable SQL views and a PL/pgSQL grade calculation function.

## Grading Criteria

| Condition | Grade |
|---|---|
| Any subject below 40 or absent | F |
| 90% and above | A+ |
| 80%–89.99% | A |
| 70%–79.99% | B |
| 60%–69.99% | C |
| 50%–59.99% | D |
| Below 50% | F |

A student must pass every subject to receive an overall PASS result.

## Project Structure

```text
Student_Performance_Dashboard/
│
├── data/
├── python/
├── supabase_sql/
├── streamlit_app/
├── documentation/
├── screenshots/
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Running the Project

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd Student_Performance_Dashboard
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
SUPABASE_URL=your_supabase_project_url
SUPABASE_KEY=your_supabase_secret_key
```

Use your own Supabase credentials. Never commit the `.env` file to GitHub.

### 4. Set up the database

Execute the SQL files in the `supabase_sql/` folder in the appropriate order using the Supabase SQL Editor.

For an already populated project, do not rerun the table creation and upload steps unnecessarily.

### 5. Run the dashboard

```bash
streamlit run streamlit_app/app.py
```

## Project Results

The current dataset contains:

- 20 students.
- 100 subject-wise examination records.
- 20 attendance records.
- 85% overall pass percentage.
- 72.69% average academic percentage.
- 7 students below the 75% attendance threshold.

## Documentation

Additional project documentation is available in the `documentation/` folder, including:

- Problem statement.
- KPI definitions.
- Database schema.
- Data quality report.
- Analytical insights.

## Author

Developed as a student data analytics project.