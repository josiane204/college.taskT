from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QDialog, QLabel, QLineEdit, QVBoxLayout, QFrame
from backend import student_service as svc
from backend.db import DatabaseError
from backend.validators import ValidationError
from gui.widgets import make_button
import config


class LoginDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.student = None
        self.setWindowTitle(config.APP_TITLE)
        self.setFixedSize(420, 430)
        self.setStyleSheet("QDialog { background: qlineargradient(x1:0,y1:0,x2:1,y2:1, "
                           "stop:0 #364FC7, stop:1 #7048E8); }")
        lay = QVBoxLayout(self); lay.setContentsMargins(30, 30, 30, 30)
        card = QFrame(); card.setObjectName("card")
        card.setStyleSheet("QFrame#card { background: white; border-radius: 18px; border: none; }")
        c = QVBoxLayout(card); c.setContentsMargins(28, 28, 28, 28); c.setSpacing(12)
        icon = QLabel("🎓"); icon.setAlignment(Qt.AlignCenter); icon.setStyleSheet("font-size: 46px;")
        title = QLabel(config.APP_TITLE); title.setObjectName("pageTitle"); title.setAlignment(Qt.AlignCenter)
        sub = QLabel("Sign in with your student code"); sub.setObjectName("pageSub"); sub.setAlignment(Qt.AlignCenter)
        self.code = QLineEdit(); self.code.setPlaceholderText("Example: 20240101"); self.code.setAlignment(Qt.AlignCenter)
        self.code.returnPressed.connect(self.login)
        self.msg = QLabel(""); self.msg.setAlignment(Qt.AlignCenter); self.msg.setWordWrap(True)
        self.msg.setStyleSheet("color: #E03131;")
        hint = QLabel("Demo codes: 20240101 • 20240102 • 20240203"); hint.setObjectName("pageSub")
        hint.setAlignment(Qt.AlignCenter)
        for w in (icon, title, sub, self.code, make_button("Sign in", "purple", self.login), self.msg, hint):
            c.addWidget(w)
        lay.addWidget(card)

    def login(self):
        try:
            self.student = svc.authenticate(self.code.text())
            self.accept()
        except (ValidationError, DatabaseError) as exc:
            self.msg.setText(str(exc))
