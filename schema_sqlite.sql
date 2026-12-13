-- schema_sqlite.sql  (SQL part 1 of 2: database structure)
-- Creates the 6 tables of the Student Portal database and the v_grades view used for GPA.
-- Run this FIRST, then load your data, then run queries.sql.
--
-- Tables:
--   departments  - departments
--   students     - student info (code, name, level, department, advisor, current semester)
--   courses      - courses with credit hours
--   enrollments  - a student taking a course in a semester + score + status (many-to-many link)
--   exams        - exams per course (type, date, time, hall)
--   tasks        - student tasks / deadlines
--   v_grades     - view that turns scores into letter grades and grade points
--
-- Relationships: department 1-N students, department 1-N courses,
--   students N-N courses (through enrollments), courses 1-N exams, students/courses 1-N tasks.
-- Safe to run more than once (it drops the old objects first).

PRAGMA foreign_keys = ON;

DROP VIEW IF EXISTS v_grades;
DROP VIEW IF EXISTS v_grades;
DROP TABLE IF EXISTS tasks;
DROP TABLE IF EXISTS exams;
DROP TABLE IF EXISTS enrollments;
DROP TABLE IF EXISTS courses;
DROP TABLE IF EXISTS students;
DROP TABLE IF EXISTS departments;

CREATE TABLE departments (
    department_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name          TEXT NOT NULL UNIQUE
);
CREATE TABLE students (
    student_id       INTEGER PRIMARY KEY AUTOINCREMENT,
    student_code     TEXT NOT NULL UNIQUE,
    full_name        TEXT NOT NULL,
    email            TEXT,
    phone            TEXT,
    level            TEXT NOT NULL,
    department_id    INTEGER NOT NULL REFERENCES departments(department_id),
    advisor          TEXT,
    current_semester TEXT NOT NULL
);
CREATE TABLE courses (
    course_id     INTEGER PRIMARY KEY AUTOINCREMENT,
    course_code   TEXT NOT NULL UNIQUE,
    course_name   TEXT NOT NULL,
    credits       INTEGER NOT NULL CHECK (credits BETWEEN 1 AND 6),
    department_id INTEGER NOT NULL REFERENCES departments(department_id)
);
CREATE TABLE enrollments (
    enrollment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id    INTEGER NOT NULL REFERENCES students(student_id),
    course_id     INTEGER NOT NULL REFERENCES courses(course_id),
    semester      TEXT NOT NULL,
    semester_no   INTEGER NOT NULL,
    score         REAL CHECK (score BETWEEN 0 AND 100),
    status        TEXT NOT NULL CHECK (status IN ('completed','in_progress')),
    UNIQUE (student_id, course_id, semester)
);
CREATE TABLE exams (
    exam_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    course_id INTEGER NOT NULL REFERENCES courses(course_id),
    exam_type TEXT NOT NULL,
    exam_date TEXT NOT NULL,
    exam_time TEXT NOT NULL,
    hall      TEXT
);
CREATE TABLE tasks (
    task_id    INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL REFERENCES students(student_id),
    course_id  INTEGER NOT NULL REFERENCES courses(course_id),
    title      TEXT NOT NULL,
    due_date   TEXT NOT NULL,
    status     TEXT NOT NULL DEFAULT 'pending'
               CHECK (status IN ('pending','in_progress','done'))
);
CREATE INDEX IX_enr_student  ON enrollments(student_id);
CREATE INDEX IX_tasks_student ON tasks(student_id, status);
CREATE INDEX IX_exams_course ON exams(course_id, exam_date);

-- ============================================================
-- GPA VIEW
-- Converts each score (out of 100) to a letter grade and grade points (out of 4).
-- Only completed courses are included. The scale is the common Egyptian-university
-- one; adjust it to your faculty's bylaws if needed.
-- GPA formula:  GPA = sum(grade points x credit hours) / sum(credit hours)
-- ============================================================
CREATE VIEW v_grades AS
SELECT
    e.enrollment_id, e.student_id, e.course_id,
    e.semester, e.semester_no, e.score,
    c.course_code, c.course_name, c.credits,
    CASE WHEN e.score >= 93 THEN 'A'
         WHEN e.score >= 89 THEN 'A-'
         WHEN e.score >= 84 THEN 'B+'
         WHEN e.score >= 80 THEN 'B'
         WHEN e.score >= 76 THEN 'B-'
         WHEN e.score >= 73 THEN 'C+'
         WHEN e.score >= 70 THEN 'C'
         WHEN e.score >= 67 THEN 'C-'
         WHEN e.score >= 64 THEN 'D+'
         WHEN e.score >= 60 THEN 'D'
         ELSE 'F' END AS letter,
    CASE WHEN e.score >= 93 THEN 4.0
         WHEN e.score >= 89 THEN 3.7
         WHEN e.score >= 84 THEN 3.3
         WHEN e.score >= 80 THEN 3.0
         WHEN e.score >= 76 THEN 2.7
         WHEN e.score >= 73 THEN 2.3
         WHEN e.score >= 70 THEN 2.0
         WHEN e.score >= 67 THEN 1.7
         WHEN e.score >= 64 THEN 1.3
         WHEN e.score >= 60 THEN 1.0
         ELSE 0.0 END AS points
FROM enrollments e
JOIN courses c ON c.course_id = e.course_id
WHERE e.status = 'completed';
