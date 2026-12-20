"""Calculations: Grades, GPA, Days Remaining"""

from datetime import date, datetime

GRADE_TABLE = [
    (95, "A+", 4.0), (90, "A", 4.0), (85, "A-", 3.7),
    (80, "B+", 3.3), (75, "B", 3.0), (70, "B-", 2.7),
    (65, "C+", 2.4), (60, "C", 2.1), (55, "C-", 1.8),
    (53, "D+", 1.5), (50, "D", 1.0), (0, "F", 0.0)
]


def grade_for(score):
    if score is None:
        return "—", None
    for low, letter, points in GRADE_TABLE:
        if score >= low:
            return letter, points
    return "F", 0.0


def calc_gpa(rows):
    total_pts = total_cr = 0.0
    for r in rows:
        _, pts = grade_for(r.get("score"))
        if pts is None:
            continue
        total_pts += pts * r["credits"]
        total_cr += r["credits"]
    return round(total_pts / total_cr, 2) if total_cr else 0.0


def standing(gpa):
    if gpa >= 4.00:
        return "A+"
    if gpa >= 3.70:
        return "A"
    if gpa >= 3.30:
        return "B+"
    if gpa >= 3.00:
        return "B"
    if gpa >= 2.00:
        return "C"
    if gpa >= 1.00:
        return "D"
    return "F"


def to_date(value):
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    return datetime.strptime(str(value)[:10], "%Y-%m-%d").date()


def days_left(value, today=None):
    return (to_date(value) - (today or date.today())).days


def days_left_text(value, today=None):
    n = days_left(value, today)
    if n < 0:
        return "Expired"
    if n == 0:
        return "Today"
    if n == 1:
        return "Tomorrow"
    return f"{n} days"

if __name__ == "__main__":
    rows = [
        {"score": 95, "credits": 3},
        {"score": 85, "credits": 4},
        {"score": 75, "credits": 3}
    ]
    gpa = calc_gpa(rows)
    print(f"GPA: {gpa}")