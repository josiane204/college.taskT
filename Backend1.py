"""backend1: INSERT / UPDATE / DELETE"""  # noqa: N999


from backend import db
from backend.validators import ValidationError, validate_exam, validate_task

_CURRENT = ("(SELECT course_id FROM enrollments "
            "WHERE student_id = ? AND status = 'in_progress')")


def _check_course(student_id, course_id):
    rows = db.query(
        "SELECT 1 AS ok FROM enrollments "
        "WHERE student_id = ? AND course_id = ? "
        "AND status = 'in_progress'",
        (student_id, course_id))
    if not rows:
        raise ValidationError(
            "This course is not part of the current semester's courses.")


def add_task(student_id, title, course_id, due_date, status="pending"):
    v = validate_task(title, course_id, due_date, status)
    _check_course(student_id, v["course_id"])
    return db.execute(
        "INSERT INTO tasks (student_id, course_id, title, due_date, status) "
        "VALUES (?, ?, ?, ?, ?)",
        (student_id, v["course_id"], v["title"], v["due_date"], v["status"]))


def update_task(student_id, task_id, title, course_id, due_date, status):
    v = validate_task(title, course_id, due_date, status)
    _check_course(student_id, v["course_id"])
    n = db.execute(
        "UPDATE tasks SET title = ?, course_id = ?, due_date = ?, status = ? "
        "WHERE task_id = ? AND student_id = ?",
        (v["title"], v["course_id"], v["due_date"], v["status"], task_id,
         student_id))
    if n == 0:
        raise ValidationError("Task not found.")
    return n


def set_task_status(student_id, task_id, status):
    validate_task("xxx", 1, "2000-01-01", status)
    return db.execute(
        "UPDATE tasks SET status = ? "
        "WHERE task_id = ? AND student_id = ?",
        (status, task_id, student_id))


def delete_task(student_id, task_id):
    n = db.execute("DELETE FROM tasks WHERE task_id = ? AND student_id = ?",
                   (task_id, student_id))
    if n == 0:
        raise ValidationError("Task not found.")
    return n


# ---------- Exams ----------
def add_exam(student_id, course_id, exam_type, exam_date, exam_time, hall):
    v = validate_exam(course_id, exam_type, exam_date, exam_time, hall)
    _check_course(student_id, v["course_id"])
    return db.execute(
        "INSERT INTO exams (course_id, exam_type, exam_date, exam_time, hall) "
        "VALUES (?, ?, ?, ?, ?)",
        (v["course_id"], v["exam_type"], v["exam_date"], v["exam_time"],
         v["hall"]))


def update_exam(student_id, exam_id, course_id, exam_type, exam_date,
                exam_time, hall):
    v = validate_exam(course_id, exam_type, exam_date, exam_time, hall)
    _check_course(student_id, v["course_id"])
    n = db.execute(
        "UPDATE exams SET course_id = ?, exam_type = ?, exam_date = ?, "
        "exam_time = ?, hall = ? WHERE exam_id = ? "
        "AND course_id IN " + _CURRENT,
        (v["course_id"], v["exam_type"], v["exam_date"], v["exam_time"],
         v["hall"], exam_id, student_id))
    if n == 0:
        raise ValidationError("Exam not found.")
    return n


def delete_exam(student_id, exam_id):
    n = db.execute("DELETE FROM exams WHERE exam_id = ? AND course_id IN " +
                   _CURRENT, (exam_id, student_id))
    if n == 0:
        raise ValidationError("Exam not found.")
    return n
