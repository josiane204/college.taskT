"""Add / edit dialogs"""
from PyQt5.QtCore import QDate, QTime
from PyQt5.QtWidgets import (QComboBox, QDateEdit, QDialog, QDialogButtonBox, QFormLayout,
                             QLineEdit, QTimeEdit, QVBoxLayout, QLabel, QMessageBox)
from backend import validators
from backend.constants import TASK_STATUS, EXAM_TYPES


class _BaseDialog(QDialog):
    def __init__(self, title, parent=None):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setMinimumWidth(420)
        self.form = QFormLayout()
        self.form.setSpacing(12)
        head = QLabel(title); head.setObjectName("sectionTitle")
        self.buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        self.buttons.button(QDialogButtonBox.Ok).setText("Save")
        self.buttons.button(QDialogButtonBox.Cancel).setText("Cancel")
        self.buttons.button(QDialogButtonBox.Cancel).setProperty("kind", "gray")
        self.buttons.accepted.connect(self.accept)
        self.buttons.rejected.connect(self.reject)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(22, 20, 22, 20)
        lay.addWidget(head); lay.addLayout(self.form); lay.addWidget(self.buttons)

    def _courses_combo(self, courses, current=None):
        cb = QComboBox()
        for cid, name in courses:
            cb.addItem(name, cid)
        if current is not None:
            i = cb.findData(current)
            if i >= 0:
                cb.setCurrentIndex(i)
        return cb

    def accept(self):
        try:
            self.validate()
        except validators.ValidationError as exc:
            QMessageBox.warning(self, "Invalid data", str(exc))
            return
        super().accept()


class TaskDialog(_BaseDialog):
    def __init__(self, courses, task=None, parent=None):
        super().__init__("Edit Task" if task else "Add New Task", parent)
        self.title = QLineEdit(task["title"] if task else "")
        self.course = self._courses_combo(courses, task["course_id"] if task else None)
        self.due = QDateEdit(); self.due.setCalendarPopup(True)
        self.due.setDisplayFormat("yyyy-MM-dd")
        self.due.setDate(QDate.fromString(task["due_date"], "yyyy-MM-dd") if task
                         else QDate.currentDate().addDays(7))
        self.status = QComboBox()
        for k, v in TASK_STATUS.items():
            self.status.addItem(v, k)
        if task:
            self.status.setCurrentIndex(self.status.findData(task["status"]))
        for label, w in [("Title", self.title), ("Course", self.course),
                         ("Due date", self.due), ("Status", self.status)]:
            self.form.addRow(label, w)

    def values(self):
        return dict(title=self.title.text(), course_id=self.course.currentData(),
                    due_date=self.due.date().toString("yyyy-MM-dd"),
                    status=self.status.currentData())

    def validate(self):
        validators.validate_task(**self.values())


class ExamDialog(_BaseDialog):
    def __init__(self, courses, exam=None, parent=None):
        super().__init__("Edit Exam" if exam else "Add New Exam", parent)
        self.course = self._courses_combo(courses, exam["course_id"] if exam else None)
        self.type = QComboBox(); self.type.addItems(EXAM_TYPES)
        if exam:
            self.type.setCurrentText(exam["exam_type"])
        self.date = QDateEdit(); self.date.setCalendarPopup(True)
        self.date.setDisplayFormat("yyyy-MM-dd")
        self.date.setDate(QDate.fromString(exam["exam_date"], "yyyy-MM-dd") if exam
                          else QDate.currentDate().addDays(14))
        self.time = QTimeEdit(); self.time.setDisplayFormat("HH:mm")
        self.time.setTime(QTime.fromString(exam["exam_time"], "HH:mm") if exam else QTime(10, 0))
        self.hall = QLineEdit(exam["hall"] if exam else "")
        for label, w in [("Course", self.course), ("Exam type", self.type),
                         ("Date", self.date), ("Time", self.time), ("Hall", self.hall)]:
            self.form.addRow(label, w)

    def values(self):
        return dict(course_id=self.course.currentData(), exam_type=self.type.currentText(),
                    exam_date=self.date.date().toString("yyyy-MM-dd"),
                    exam_time=self.time.time().toString("HH:mm"), hall=self.hall.text())

    def validate(self):
        validators.validate_exam(**self.values())
