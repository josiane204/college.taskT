from PyQt5.QtWidgets import QComboBox, QHBoxLayout, QLabel, QLineEdit, QVBoxLayout
from backend import student_service as svc
from backend.calculations import calc_gpa
from gui import styles as st
from gui.widgets import BasePage, make_table, fill_table, page_header, show_error
from backend.db import DatabaseError

STATUS = {"completed": "Completed", "in_progress": "In progress"}


class CoursesPage(BasePage):
    def __init__(self, student):
        super().__init__()
        self.sid = student["student_id"]
        root = QVBoxLayout(self); root.setSpacing(14)
        root.addLayout(page_header("📚 Courses & Grades", "All your registered courses with scores and grades"))
        bar = QHBoxLayout()
        self.sem = QComboBox(); self.sem.setMinimumWidth(170)
        self.search = QLineEdit(); self.search.setPlaceholderText("🔍 Search by course name or code...")
        bar.addWidget(QLabel("Semester:")); bar.addWidget(self.sem); bar.addWidget(self.search, 1)
        root.addLayout(bar)
        self.table = make_table(["Code", "Course", "Credits", "Semester", "Score", "Grade", "Points", "Status"])
        root.addWidget(self.table, 1)
        self.summary = QLabel(); self.summary.setObjectName("info")
        root.addWidget(self.summary)
        self.sem.currentIndexChanged.connect(self.load)
        self.search.textChanged.connect(self.load)

    def refresh(self):
        self.sem.blockSignals(True)
        current = self.sem.currentData()
        self.sem.clear(); self.sem.addItem("All semesters", None)
        for s in svc.get_semesters(self.sid):
            self.sem.addItem(s, s)
        i = self.sem.findData(current)
        self.sem.setCurrentIndex(max(i, 0))
        self.sem.blockSignals(False)
        self.load()

    def load(self):
        try:
            rows = svc.get_courses(self.sid, self.sem.currentData(), self.search.text())
        except DatabaseError as exc:
            return show_error(self, exc)
        data, colors = [], {}
        for i, r in enumerate(rows):
            pts = "—" if r["points"] is None else f"{r['points']:.1f}"
            score = "—" if r["score"] is None else f"{r['score']:.1f}"
            data.append([r["course_code"], r["course_name"], r["credits"], r["semester"],
                         score, r["grade"], pts, STATUS[r["status"]]])
            if r["points"] is not None:
                colors[(i, 5)] = st.RED if r["points"] < 1 else (st.PURPLE if r["points"] >= 3.3 else st.BLUE)
        fill_table(self.table, data, colors=colors)
        graded = [r for r in rows if r["score"] is not None]
        self.summary.setText(f"Courses: {len(rows)}   |   GPA for displayed courses: "
                             f"{calc_gpa(graded):.2f}   |   Credit hours: {sum(r['credits'] for r in rows)}")
