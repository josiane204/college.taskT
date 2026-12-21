from PyQt5.QtWidgets import QFormLayout, QFrame, QLabel, QVBoxLayout
from html import escape
from backend import student_service as svc
from backend.db import DatabaseError
from gui.widgets import BasePage, page_header, show_error


class ProfilePage(BasePage):
    def __init__(self, student):
        super().__init__()
        self.student = student
        root = QVBoxLayout(self); root.setSpacing(14)
        root.addLayout(page_header("👤 Personal Information", "Your academic details registered at the university"))
        card = QFrame(); card.setObjectName("card")
        self.form = QFormLayout(card)
        self.form.setContentsMargins(30, 24, 30, 24); self.form.setSpacing(16)
        self.labels = {}
        s = student
        fields = [("Name", s["full_name"]), ("Student code", s["student_code"]),
                  ("Department", s["department"]), ("Level", s["level"]),
                  ("Current semester", s["current_semester"]), ("Academic advisor", s["advisor"]),
                  ("Email", s["email"]), ("Phone", s["phone"])]
        for k, v in fields:
            self.form.addRow(k + ":", QLabel(f"<b>{escape(str(v))}</b>"))
        self.gpa = QLabel(); self.form.addRow("Cumulative GPA:", self.gpa)
        root.addWidget(card); root.addStretch(1)

    def refresh(self):
        try:
            g = svc.get_gpa_summary(self.student["student_id"])
        except DatabaseError as exc:
            return show_error(self, exc)
        self.gpa.setText(f"<b style='color:#7048E8'>{g['gpa']:.2f}</b> ({g['standing']}) — "
                         f"{g['credits_earned']} credits earned")
