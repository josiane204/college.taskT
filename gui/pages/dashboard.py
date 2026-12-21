from PyQt5.QtWidgets import QHBoxLayout, QLabel, QProgressBar, QVBoxLayout
from backend import student_service as svc
from backend.calculations import days_left_text, days_left
from backend.constants import TASK_STATUS
from backend.db import DatabaseError
from gui import styles as st
from gui.widgets import BasePage, StatCard, make_table, fill_table, page_header, show_error


class DashboardPage(BasePage):
    def __init__(self, student):
        super().__init__()
        self.student = student
        root = QVBoxLayout(self); root.setSpacing(16)
        root.addLayout(page_header(f"Welcome, {student['full_name']} 👋",
                                   f"{student['department']} • {student['level']} • {student['current_semester']}"))
        cards = QHBoxLayout(); cards.setSpacing(14)
        self.c_gpa = StatCard("Cumulative GPA", st.PURPLE)
        self.c_credits = StatCard("Credits earned", st.BLUE)
        self.c_courses = StatCard("Current term courses", st.BLUE_DARK)
        self.c_tasks = StatCard("Pending tasks", st.ORANGE)
        for c in (self.c_gpa, self.c_credits, self.c_courses, self.c_tasks):
            cards.addWidget(c)
        root.addLayout(cards)

        self.bar = QProgressBar(); self.bar.setRange(0, 400); self.bar.setFormat("")
        self.bar.setTextVisible(False); self.bar.setFixedHeight(10)
        self.bar.setStyleSheet(
            f"QProgressBar {{ background:{st.GRAY_300}; border-radius:5px; }}"
            f"QProgressBar::chunk {{ border-radius:5px; background: qlineargradient("
            f"x1:0,y1:0,x2:1,y2:0, stop:0 {st.BLUE}, stop:1 {st.PURPLE}); }}")
        self.bar_label = QLabel(); self.bar_label.setObjectName("pageSub")
        root.addWidget(self.bar_label); root.addWidget(self.bar)

        cols = QHBoxLayout(); cols.setSpacing(16)
        left = QVBoxLayout(); right = QVBoxLayout()
        t1 = QLabel("📅 Upcoming exams"); t1.setObjectName("sectionTitle")
        t2 = QLabel("📝 Upcoming tasks"); t2.setObjectName("sectionTitle")
        self.exams = make_table(["Course", "Type", "Date", "Remaining"])
        self.tasks = make_table(["Task", "Course", "Due", "Status"])
        left.addWidget(t1); left.addWidget(self.exams)
        right.addWidget(t2); right.addWidget(self.tasks)
        cols.addLayout(left); cols.addLayout(right)
        root.addLayout(cols, 1)

    def refresh(self):
        try:
            d = svc.dashboard_summary(self.student["student_id"])
        except DatabaseError as exc:
            return show_error(self, exc)
        self.c_gpa.set(f"{d['gpa']:.2f}", f"Standing: {d['standing']}")
        self.c_credits.set(d["credits_earned"], f"of {d['credits_attempted']} registered credits")
        self.c_courses.set(d["current_courses"], f"{d['current_credits']} approved credits")
        over = f" ({d['overdue_tasks']} overdue)" if d["overdue_tasks"] else ""
        self.c_tasks.set(d["pending_tasks"], "No pending tasks 🎉" if not d["pending_tasks"] else "Needs submission" + over)
        total = 140
        self.bar.setRange(0, total); self.bar.setValue(min(total, d["credits_earned"]))
        self.bar_label.setText(f"Progress toward graduation: {d['credits_earned']} / {total} credits")

        rows, colors = [], {}
        for i, e in enumerate(d["upcoming_exams"]):
            rows.append([e["course_name"], e["exam_type"], e["exam_date"], days_left_text(e["exam_date"])])
            if days_left(e["exam_date"]) <= 3:
                colors[(i, 3)] = st.RED
        fill_table(self.exams, rows, colors=colors)
        rows, colors = [], {}
        for i, t in enumerate(d["pending_list"]):
            rows.append([t["title"], t["course_name"], t["due_date"], TASK_STATUS[t["status"]]])
            if days_left(t["due_date"]) < 0:
                colors[(i, 2)] = st.RED
        fill_table(self.tasks, rows, colors=colors)
