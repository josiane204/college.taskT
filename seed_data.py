import random
from datetime import date, timedelta

BASE = date(2026, 12, 11)     
CURRENT = "Fall 2026"

departments = [(1, "computer science"), (2, "information systems")]

students = [
    (1, "20240101", "Ahmed Mohamed Ali", "ahmed.ali@uni.edu.eg", "01012345678",
     "Third year", 1, "DR.Mona Abdelrahman", CURRENT),
    (2, "20240102", "Sara Khaled Ibrahim", "sara.khaled@uni.edu.eg", "01123456789",
     "Third year", 1, "DR.Mona Abdelrahman", CURRENT),
    (3, "20240203", "Mahmoud Hassan Fouad", "mahmoud.hassan@uni.edu.eg", "01234567890",
     "Third year", 2, "DR.Tarek Saleh", CURRENT),
    (4,"20240204", "Laila Ahmed Mostafa","laila.ahmed@uni.edu.eg","01512345678",
     "Third year" ,2,"DR.Tarek Saleh",CURRENT),
    (5, "20240205", "Nora Mohamed Hassan", "nora.mohamed@uni.edu.eg", "01212345678",
     "Third year", 2, "DR.Tarek Saleh", CURRENT),
    (6, "20240206", "Youssef Ali Ahmed", "youssef.ali@uni.edu.eg", "01234567880",
     "Third year", 2, "DR.Tarek Saleh", CURRENT),
]
_courses = [
    ("CS101", "Introduction to Programming", 3, 1, "Fall 2024"),
    ("MATH101", "Calculus", 3, 1, "Fall 2024"),
    ("PHY101", "General Physics", 3, 1, "Fall 2024"),
    ("ENG101", "English Language", 2, 1, "Fall 2024"),
    ("HUM101", "Communication Skills", 2, 1, "Fall 2024"),
    ("CS102", "Object-Oriented Programming", 3, 1, "Spring 2025"),
    ("MATH102", "Linear Algebra", 3, 1, "Spring 2025"),
    ("CS103", "Discrete Structures", 3, 1, "Spring 2025"),
    ("STAT101", "Probability and Statistics", 3, 1, "Spring 2025"),
    ("ENG102", "Technical Writing", 2, 1, "Spring 2025"),
    ("CS201", "Data Structures", 3, 1, "Fall 2025"),
    ("CS202", "Computer Organization", 3, 1, "Fall 2025"),
    ("MATH201", "Differential Equations", 3, 1, "Fall 2025"),
    ("CS203", "Systems Analysis and Design", 3, 1, "Fall 2025"),
    ("HUM201", "Professional Ethics", 2, 1, "Fall 2025"),
    ("CS204", "Algorithm Design", 3, 1, "Spring 2026"),
    ("CS205", "Operating Systems", 3, 1, "Spring 2026"),
    ("CS206", "Computer Networks", 3, 1, "Spring 2026"),
    ("MATH202", "Numerical Methods", 3, 1, "Spring 2026"),
    ("CS207", "Web Programming", 3, 1, "Spring 2026"),
    ("CS301", "Database Systems", 3, 1, "Fall 2026"),
    ("CS302", "Software Engineering", 3, 1, "Fall 2026"),
    ("CS303", "Artificial Intelligence", 3, 1, "Fall 2026"),
    ("CS304", "GUI Programming", 3, 1, "Fall 2026"),
    ("CS305", "Information Security", 3, 1, "Fall 2026"),
]
_sem_no = {"Fall 2024": 1, "Spring 2025": 2, "Fall 2025": 3, "Spring 2026": 4, "Fall 2026": 5}

courses = [(i + 1, c, n, cr, d) for i, (c, n, cr, d, _) in enumerate(_courses)]

def _build_enrollments():
    rows, eid = [], 1
    for sid in (1, 2, 3, 4, 5, 6):
        rnd = random.Random(sid * 7)
        for i, (_, _, _, _, sem) in enumerate(_courses):
            done = sem != CURRENT
            score = round(rnd.uniform(70, 99), 1) if done else None
            rows.append((eid, sid, i + 1, sem, _sem_no[sem], score,
                         "completed" if done else "in_progress"))
            eid += 1
    return rows

enrollments = _build_enrollments()

def _d(delta):
    return (BASE + timedelta(days=delta)).isoformat()

_current_ids = [i + 1 for i, c in enumerate(_courses) if c[4] == CURRENT]  
_exam_rows = []
_halls = ["Hall 101", "Hall 204", "Lab 3", "Auditorium A", "Auditorium B"]
for k, cid in enumerate(_current_ids):
    _exam_rows.append((cid, "Midterm", _d(-28 + k), "10:00", _halls[k]))
    _exam_rows.append((cid, "Final", _d(19 + k * 2), "09:00" if k % 2 == 0 else "12:00", _halls[(k + 2) % 5]))
_exam_rows.append((_current_ids[0], "Practical", _d(8), "11:00", "Lab 3"))
_exam_rows.append((_current_ids[3], "Quiz", _d(3), "10:30", "Hall 204"))
_exam_rows.append((_current_ids[1], "Quiz", _d(5), "13:00", "Hall 101"))
exams = [(i + 1,) + r for i, r in enumerate(_exam_rows)]

_c = dict(zip(["db", "se", "ai", "gui", "sec"], _current_ids))
tasks = [
    (1, 1, _c["db"], "Submit database design project (ERD)", _d(2), "in_progress"),
    (2, 1, _c["gui"], "Build the main user interface for the project", _d(6), "pending"),
    (3, 1, _c["se"], "Write the SRS requirements document", _d(4), "pending"),
    (4, 1, _c["ai"], "Solve Assignment 2 questions - Search", _d(9), "pending"),
    (5, 1, _c["sec"], "Report on types of cyber attacks", _d(12), "pending"),
    (6, 1, _c["db"], "Solve the SQL Queries sheet", _d(-5), "done"),
    (7, 1, _c["se"], "Presentation on Agile", _d(-9), "done"),
    (8, 1, _c["ai"], "Research on neural networks", _d(15), "in_progress"),
    (9, 2, _c["db"], "Submit database design project (ERD)", _d(2), "pending"),
    (10, 2, _c["gui"], "Design the login screen", _d(7), "in_progress"),
    (11, 3, _c["sec"], "Encryption report", _d(10), "pending"),
    (12, 3, _c["se"], "Draw UML diagrams", _d(5), "pending"),
    (13, 4, _c["db"], "Solve the SQL Queries sheet", _d(4), "pending"),
    (14, 4, _c["ai"], "Research on neural networks", _d(8), "in_progress"),
    (15, 5, _c["gui"], "Design the login screen", _d(6), "pending"),
    (16, 6, _c["sec"], "Encryption report", _d(9), "pending"),
]