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
CREATE INDEX IX_exams_course ON exams(course_id, exam_date);
CREATE INDEX IX_tasks_student ON tasks(student_id, status);
