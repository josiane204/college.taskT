from PyQt5.QtWidgets import QCheckBox, QDialog, QHBoxLayout, QLineEdit, QVBoxLayout
from backend import Backend1, student_service as svc
from backend.calculations import days_left, days_left_text
from backend.db import DatabaseError
from backend.validators import ValidationError
from gui import styles as st
from gui.dialogs import ExamDialog
from gui.widgets import (BasePage, make_table, fill_table, page_header, make_button,
                         selected_id, show_error, confirm)


class ExamsPage(BasePage):
    def __init__(self, student):
        super().__init__()
        self.sid = student["student_id"]
        self.rows = []
        root = QVBoxLayout(self); root.setSpacing(14)
        root.addLayout(page_header("📅 Exam Schedule", "Exams for the current term courses"))
        bar = QHBoxLayout()
        self.search = QLineEdit(); self.search.setPlaceholderText("🔍 Search by course, type or hall...")
        self.upcoming = QCheckBox("Upcoming only")
        bar.addWidget(self.search, 1); bar.addWidget(self.upcoming)
        bar.addWidget(make_button("＋ Add", "purple", self.add))
        bar.addWidget(make_button("Edit", "blue", self.edit))
        bar.addWidget(make_button("Delete", "danger", self.delete))
        root.addLayout(bar)
        self.table = make_table(["Course", "Type", "Date", "Time", "Hall", "Remaining"])
        root.addWidget(self.table, 1)
        self.search.textChanged.connect(self.refresh)
        self.upcoming.stateChanged.connect(self.refresh)

    def refresh(self):
        try:
            self.rows = svc.get_exams(self.sid, self.search.text(), self.upcoming.isChecked())
        except DatabaseError as exc:
            return show_error(self, exc)
        data, colors = [], {}
        for i, e in enumerate(self.rows):
            n = days_left(e["exam_date"])
            data.append([e["course_name"], e["exam_type"], e["exam_date"], e["exam_time"],
                         e["hall"], days_left_text(e["exam_date"])])
            colors[(i, 5)] = st.GRAY_500 if n < 0 else (st.RED if n <= 3 else st.PURPLE)
        fill_table(self.table, data, ids=[e["exam_id"] for e in self.rows], colors=colors)

    def _current(self):
        eid = selected_id(self.table)
        if eid is None:
            show_error(self, "Please select an exam from the table first.")
            return None
        return next(e for e in self.rows if e["exam_id"] == eid)

    def _run(self, fn):
        try:
            fn(); self.refresh()
        except (ValidationError, DatabaseError) as exc:
            show_error(self, exc)

    def add(self):
        d = ExamDialog(svc.get_current_courses(self.sid), parent=self)
        if d.exec_() == QDialog.Accepted:
            self._run(lambda: Backend1.add_exam(self.sid, **d.values()))

    def edit(self):
        e = self._current()
        if not e: return
        d = ExamDialog(svc.get_current_courses(self.sid), e, self)
        if d.exec_() == QDialog.Accepted:
            self._run(lambda: Backend1.update_exam(self.sid, e["exam_id"], **d.values()))

    def delete(self):
        e = self._current()
        if e and confirm(self, f"Delete the {e['course_name']} exam ({e['exam_type']})?"):
            self._run(lambda: Backend1.delete_exam(self.sid, e["exam_id"]))
