from backend import db
from backend.calculations import grade_for, calc_gpa, standing, days_left
from backend.validators import validate_student_code, ValidationError


def authenticate(code):
    code = validate_student_code(code)

    sql = """
        SELECT s.student_id, s.student_code, s.full_name,
               s.email, s.phone, s.level, s.advisor,
               s.current_semester, d.name AS department
        FROM students s
        JOIN departments d ON d.department_id = s.department_id
        WHERE s.student_code = ?
    """

    rows = db.query(sql, (code,))

    if not rows:
        raise ValidationError("Student code not found.")

    return rows[0]


def get_semesters(student_id):
    sql = """
        SELECT DISTINCT semester, semester_no
        FROM enrollments
        WHERE student_id = ?
        ORDER BY semester_no DESC
    """

    rows = db.query(sql, (student_id,))

    return [row["semester"] for row in rows]


def get_courses(student_id, semester=None, search=""):
    sql = """
        SELECT e.enrollment_id, c.course_code, c.course_name,
               c.credits, e.semester, e.score, e.status
        FROM enrollments e
        JOIN courses c ON c.course_id = e.course_id
        WHERE e.student_id = ?
    """

    params = [student_id]

    if semester:
        sql += " AND e.semester = ?"
        params.append(semester)

    search = str(search or "").strip()

    if search:
        sql += " AND (c.course_name LIKE ? OR c.course_code LIKE ?)"
        params.extend([f"%{search}%", f"%{search}%"])

    sql += " ORDER BY e.semester_no DESC, c.course_code"

    rows = db.query(sql, params)

    for row in rows:
        if row["score"] is not None:
            row["score"] = float(row["score"])

        row["grade"], row["points"] = grade_for(row["score"])

    return rows


def get_gpa_summary(student_id):
    courses = get_courses(student_id)

    completed = [course for course in courses if course["status"] == "completed"]

    passed = [
        course
        for course in completed
        if course["points"] is not None and course["points"] > 0
    ]

    gpa = calc_gpa(completed)

    return {
        "gpa": gpa,
        "standing": standing(gpa),
        "credits_earned": sum(course["credits"] for course in passed),
        "credits_attempted": sum(course["credits"] for course in completed),
    }


def get_current_courses(student_id):
    sql = """
        SELECT c.course_id, c.course_name
        FROM enrollments e
        JOIN courses c ON c.course_id = e.course_id
        WHERE e.student_id = ? AND e.status = 'in_progress'
        ORDER BY c.course_name
    """

    rows = db.query(sql, (student_id,))

    return [(row["course_id"], row["course_name"]) for row in rows]


def get_exams(student_id, search="", upcoming_only=False):
    sql = """
        SELECT x.exam_id, x.course_id, c.course_name,
               x.exam_type, x.exam_date, x.exam_time, x.hall
        FROM exams x
        JOIN courses c ON c.course_id = x.course_id
        WHERE x.course_id IN (
            SELECT course_id
            FROM enrollments
            WHERE student_id = ? AND status = 'in_progress'
        )
    """

    params = [student_id]
    search = str(search or "").strip()

    if search:
        sql += """
            AND (c.course_name LIKE ?
            OR x.exam_type LIKE ?
            OR x.hall LIKE ?)
        """
        params.extend([f"%{search}%"] * 3)

    sql += " ORDER BY x.exam_date, x.exam_time"

    rows = db.query(sql, params)

    for row in rows:
        row["exam_date"] = str(row["exam_date"])[:10]
        row["exam_time"] = str(row["exam_time"])[:5]

    if upcoming_only:
        rows = [row for row in rows if days_left(row["exam_date"]) >= 0]

    return rows


def get_tasks(student_id, status=None, search=""):
    sql = """
        SELECT t.task_id, t.course_id, c.course_name,
               t.title, t.due_date, t.status
        FROM tasks t
        JOIN courses c ON c.course_id = t.course_id
        WHERE t.student_id = ?
    """

    params = [student_id]
    search = str(search or "").strip()

    if status:
        sql += " AND t.status = ?"
        params.append(status)

    if search:
        sql += " AND (t.title LIKE ? OR c.course_name LIKE ?)"
        params.extend([f"%{search}%", f"%{search}%"])

    sql += """
        ORDER BY CASE WHEN t.status = 'done' THEN 1 ELSE 0 END,
        t.due_date
    """

    rows = db.query(sql, params)

    for row in rows:
        row["due_date"] = str(row["due_date"])[:10]

    return rows


def dashboard_summary(student_id):
    gpa = get_gpa_summary(student_id)

    courses = get_courses(student_id)
    current_courses = [
        course for course in courses if course["status"] == "in_progress"
    ]

    tasks = get_tasks(student_id)
    pending_tasks = [task for task in tasks if task["status"] != "done"]

    upcoming_exams = get_exams(student_id, upcoming_only=True)

    return {
        **gpa,
        "current_courses": len(current_courses),
        "current_credits": sum(course["credits"] for course in current_courses),
        "pending_tasks": len(pending_tasks),
        "overdue_tasks": sum(
            1 for task in pending_tasks if days_left(task["due_date"]) < 0
        ),
        "next_exam": upcoming_exams[0] if upcoming_exams else None,
        "upcoming_exams": upcoming_exams[:5],
        "pending_list": pending_tasks[:5],
    }
