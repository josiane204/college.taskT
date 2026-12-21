from PyQt5.QtWidgets import QComboBox, QDialog, QHBoxLayout, QLabel, QLineEdit, QVBoxLayout
from backend import Backend1, student_service as svc
from backend.calculations import days_left, days_left_text
from backend.constants import TASK_STATUS
from backend.db import DatabaseError
from backend.validators import ValidationError
from gui import styles as st
from gui.dialogs import TaskDialog
from gui.widgets import (BasePage, make_table, fill_table, page_header, make_button,
                         selected_id, show_error, confirm)

STATUS_COLOR = {"pending": st.ORANGE, "in_progress": st.BLUE, "done": st.GREEN}


class TasksPage(BasePage):
    def __init__(self, student):
        super().__init__()
        self.sid = student["student_id"]
        self.rows = []
        root = QVBoxLayout(self); root.setSpacing(14)
        root.addLayout(page_header("📝 My Tasks", "Required assignments, projects and reports"))
        bar = QHBoxLayout()
        self.status = QComboBox(); self.status.addItem("All statuses", None)
        for k, v in TASK_STATUS.items():
            self.status.addItem(v, k)
        self.search = QLineEdit(); self.search.setPlaceholderText("🔍 Search by task title or course...")
        bar.addWidget(QLabel("Status:")); bar.addWidget(self.status); bar.addWidget(self.search, 1)
        root.addLayout(bar)
        btns = QHBoxLayout()
        btns.addWidget(make_button("＋ Add Task", "purple", self.add))
        btns.addWidget(make_button("Edit", "blue", self.edit))
        btns.addWidget(make_button("✓ Mark as Done", "gray", self.mark_done))
        btns.addWidget(make_button("Delete", "danger", self.delete))
        btns.addStretch(1)
        root.addLayout(btns)
        self.table = make_table(["Task", "Course", "Due date", "Remaining", "Status"])
        root.addWidget(self.table, 1)
        self.status.currentIndexChanged.connect(self.refresh)
        self.search.textChanged.connect(self.refresh)

    def refresh(self):
        try:
            self.rows = svc.get_tasks(self.sid, self.status.currentData(), self.search.text())
        except DatabaseError as exc:
            return show_error(self, exc)
        data, colors = [], {}
        for i, t in enumerate(self.rows):
            done = t["status"] == "done"
            data.append([t["title"], t["course_name"], t["due_date"],
                         "—" if done else days_left_text(t["due_date"]), TASK_STATUS[t["status"]]])
            colors[(i, 4)] = STATUS_COLOR[t["status"]]
            if not done and days_left(t["due_date"]) <= 2:
                colors[(i, 3)] = st.RED
        fill_table(self.table, data, ids=[t["task_id"] for t in self.rows], colors=colors)

    def _current(self):
        tid = selected_id(self.table)
        if tid is None:
            show_error(self, "Please select a task from the table first.")
            return None
        return next(t for t in self.rows if t["task_id"] == tid)

    def _run(self, fn):
        try:
            fn(); self.refresh()
        except (ValidationError, DatabaseError) as exc:
            show_error(self, exc)

    def add(self):
        d = TaskDialog(svc.get_current_courses(self.sid), parent=self)
        if d.exec_() == QDialog.Accepted:
            self._run(lambda: Backend1.add_task(self.sid, **d.values()))

    def edit(self):
        t = self._current()
        if not t: return
        d = TaskDialog(svc.get_current_courses(self.sid), t, self)
        if d.exec_() == QDialog.Accepted:
            self._run(lambda: Backend1.update_task(self.sid, t["task_id"], **d.values()))

    def mark_done(self):
        t = self._current()
        if t:
            self._run(lambda: Backend1.set_task_status(self.sid, t["task_id"], "done"))

    def delete(self):
        t = self._current()
        if t and confirm(self, f"Delete task: {t['title']}?"):
            self._run(lambda: Backend1.delete_task(self.sid, t["task_id"]))
