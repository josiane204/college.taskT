"""Main window + page navigation"""
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QButtonGroup, QFrame, QHBoxLayout, QLabel, QMainWindow,
                             QPushButton, QStackedWidget, QVBoxLayout, QWidget)
import config
from gui.pages.dashboard import DashboardPage
from gui.pages.courses import CoursesPage
from gui.pages.exams import ExamsPage
from gui.pages.tasks import TasksPage
from gui.pages.profile import ProfilePage


class MainWindow(QMainWindow):
    def __init__(self, student):
        super().__init__()
        self.student = student
        self.logged_out = False
        self.setWindowTitle(f"{config.APP_TITLE} - {student['full_name']}")
        self.resize(1180, 740); self.setMinimumSize(980, 620)

        central = QWidget(); self.setCentralWidget(central)
        root = QHBoxLayout(central); root.setContentsMargins(0, 0, 0, 0); root.setSpacing(0)

        # ----- Sidebar -----
        side = QFrame(); side.setObjectName("sidebar"); side.setFixedWidth(230)
        sl = QVBoxLayout(side); sl.setContentsMargins(14, 22, 14, 18); sl.setSpacing(6)
        title = QLabel("🎓 " + config.APP_TITLE); title.setObjectName("appTitle"); title.setWordWrap(True)
        name = QLabel(student["full_name"]); name.setObjectName("sideName"); name.setWordWrap(True)
        sub = QLabel(f"{student['student_code']} • {student['level']}"); sub.setObjectName("sideSub")
        sl.addWidget(title); sl.addSpacing(14); sl.addWidget(name); sl.addWidget(sub); sl.addSpacing(18)

        self.stack = QStackedWidget()
        self.group = QButtonGroup(self); self.group.setExclusive(True)
        pages = [("🏠  Home", DashboardPage), ("📚  Courses & Grades", CoursesPage),
                 ("📅  Exams", ExamsPage), ("📝  My Tasks", TasksPage),
                 ("👤  My Profile", ProfilePage)]
        self.pages = []
        for i, (label, cls) in enumerate(pages):
            page = cls(student)
            holder = QWidget(); holder.setObjectName("content")
            hl = QVBoxLayout(holder); hl.setContentsMargins(26, 22, 26, 20); hl.addWidget(page)
            self.stack.addWidget(holder); self.pages.append(page)
            btn = QPushButton(label); btn.setCheckable(True); btn.setProperty("nav", True)
            btn.setCursor(Qt.PointingHandCursor)
            self.group.addButton(btn, i); sl.addWidget(btn)
        sl.addStretch(1)
        logout = QPushButton("⎋  Sign out"); logout.setObjectName("logout")
        logout.setCursor(Qt.PointingHandCursor); logout.clicked.connect(self.logout)
        sl.addWidget(logout)

        root.addWidget(side); root.addWidget(self.stack, 1)
        self.group.idClicked.connect(self.go_to)
        self.group.button(0).setChecked(True)
        self.go_to(0)

    def go_to(self, index):
        self.stack.setCurrentIndex(index)
        self.pages[index].refresh()

    def logout(self):
        self.logged_out = True
        self.close()
