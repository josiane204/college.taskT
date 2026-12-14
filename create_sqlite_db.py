import os, sqlite3, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seed_data as s

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "student_portal.db")

TABLES = [
    ("departments", "department_id, name", s.departments),
    ("students", "student_id, student_code, full_name, email, phone, level, department_id, advisor, current_semester", s.students),
    ("courses", "course_id, course_code, course_name, credits, department_id", s.courses),
    ("enrollments", "enrollment_id, student_id, course_id, semester, semester_no, score, status", s.enrollments),
    ("exams", "exam_id, course_id, exam_type, exam_date, exam_time, hall", s.exams),
    ("tasks", "task_id, student_id, course_id, title, due_date, status", s.tasks),
]

def build_sqlite():
    if os.path.exists(DB):
        os.remove(DB)
    con = sqlite3.connect(DB)
    con.execute("PRAGMA foreign_keys = ON")
    with open(os.path.join(HERE, "schema_sqlite.sql"), encoding="utf-8") as f:
        con.executescript(f.read())
    for name, cols, rows in TABLES:
        ph = ",".join("?" * len(rows[0]))
        con.executemany(f"INSERT INTO {name} ({cols}) VALUES ({ph})", rows)
    con.commit()
    con.close()

def _lit(v):
    if v is None:
        return "NULL"
    if isinstance(v, bool):
        return "1" if v else "0"
    if isinstance(v, (int, float)):
        return str(v)
    return "N'" + str(v).replace("'", "''") + "'"

def build_sqlserver_seed():
    out = ["USE StudentPortal;", "GO", ""]
    for name, cols, rows in TABLES:
        out.append(f"SET IDENTITY_INSERT {name} ON;")
        for r in rows:
            out.append(f"INSERT INTO {name} ({cols}) VALUES ({', '.join(_lit(v) for v in r)});")
        out.append(f"SET IDENTITY_INSERT {name} OFF;")
        out.append("GO\n")
    with open(os.path.join(HERE, "seed_sqlserver.sql"), "w", encoding="utf-8-sig") as f:
        f.write("\n".join(out))

if __name__ == "__main__":
    build_sqlite()
    build_sqlserver_seed()
    print("Created:", DB, "and seed_sqlserver.sql")