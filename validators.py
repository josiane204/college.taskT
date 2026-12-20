from datetime import datetime
from constants import TASK_STATUS, EXAM_TYPES


class ValidationError(Exception):
    pass


def _text(value, field, min_length, max_length):
    value = str(value or "").strip()

    if len(value) < min_length:
        raise ValidationError(f"{field} must be at least {min_length} characters.")

    if len(value) > max_length:
        raise ValidationError(f"{field} must not exceed {max_length} characters.")

    return value


def _date(value, field):
    try:
        date_value = datetime.strptime(str(value).strip(), "%Y-%m-%d")
        return date_value.strftime("%Y-%m-%d")
    except (ValueError, TypeError):
        raise ValidationError(f"{field} must be in YYYY-MM-DD format.")


def _time(value):
    try:
        time_value = datetime.strptime(str(value).strip(), "%H:%M")
        return time_value.strftime("%H:%M")
    except (ValueError, TypeError):
        raise ValidationError("Exam time must be in HH:MM format.")


def validate_student_code(code):
    code = str(code or "").strip()

    if not code:
        raise ValidationError("Student code is required.")

    if not code.isdigit() or not 6 <= len(code) <= 12:
        raise ValidationError("Student code must contain 6 to 12 digits.")

    return code


def validate_task(title, course_id, due_date, status):
    if course_id is None:
        raise ValidationError("Please select a course.")

    if status not in TASK_STATUS:
        raise ValidationError("Invalid task status.")

    try:
        course_id = int(course_id)
        if course_id <= 0:
            raise ValueError
    except (ValueError, TypeError):
        raise ValidationError("Invalid course ID.")

    return {
        "title": _text(title, "Task title", 3, 150),
        "course_id": course_id,
        "due_date": _date(due_date, "Due date"),
        "status": status,
    }


def validate_exam(course_id, exam_type, exam_date, exam_time, hall):
    if course_id is None:
        raise ValidationError("Please select a course.")

    if exam_type not in EXAM_TYPES:
        raise ValidationError("Invalid exam type.")

    try:
        course_id = int(course_id)
        if course_id <= 0:
            raise ValueError
    except (ValueError, TypeError):
        raise ValidationError("Invalid course ID.")

    return {
        "course_id": course_id,
        "exam_type": exam_type,
        "exam_date": _date(exam_date, "Exam date"),
        "exam_time": _time(exam_time),
        "hall": _text(hall, "Hall", 1, 60),
    }
