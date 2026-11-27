-- =========================================
-- STUDENT PERFORMANCE DASHBOARD
-- ADDITIONAL CONSTRAINTS AND SECURITY
-- =========================================

-- Existing constraints are defined in
-- 01_create_tables.sql.

-- Enable Row Level Security (RLS)
-- on all three tables.

ALTER TABLE public.students ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.marks ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.attendance ENABLE ROW LEVEL SECURITY;