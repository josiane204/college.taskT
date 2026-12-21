"""GUI Developer: unified look and feel (colors: blue / purple / gray)"""

BLUE = "#4263EB"
BLUE_DARK = "#364FC7"
PURPLE = "#7048E8"
PURPLE_DARK = "#5F3DC4"
PURPLE_LIGHT = "#F3F0FF"
BLUE_LIGHT = "#EDF2FF"
GRAY_900 = "#343A40"
GRAY_700 = "#495057"
GRAY_500 = "#868E96"
GRAY_300 = "#DEE2E6"
GRAY_100 = "#F1F3F5"
BG = "#F4F5FB"
WHITE = "#FFFFFF"
GREEN = "#2F9E44"
ORANGE = "#E8590C"
RED = "#E03131"

STYLESHEET = f"""
* {{ font-family: 'Segoe UI', 'Tahoma', 'Noto Sans Arabic', sans-serif; }}
QWidget {{ color: {GRAY_700}; font-size: 13px; }}
QMainWindow, QDialog, QWidget#content {{ background: {BG}; }}

/* ---------- Sidebar ---------- */
QFrame#sidebar {{
    background: qlineargradient(x1:0,y1:0,x2:0,y2:1, stop:0 {BLUE_DARK}, stop:1 {PURPLE_DARK});
}}
QFrame#sidebar QLabel {{ color: white; background: transparent; }}
QLabel#appTitle {{ font-size: 18px; font-weight: bold; }}
QLabel#sideName {{ font-size: 14px; font-weight: bold; }}
QLabel#sideSub {{ color: #D0BFFF; font-size: 12px; }}
QPushButton[nav="true"] {{
    background: transparent; color: #E5DBFF; border: none; border-radius: 10px;
    padding: 12px 16px; text-align: left; font-size: 14px;
}}
QPushButton[nav="true"]:hover {{ background: rgba(255,255,255,0.10); }}
QPushButton[nav="true"]:checked {{ background: rgba(255,255,255,0.22); color: white; font-weight: bold; }}
QPushButton#logout {{
    background: rgba(255,255,255,0.12); color: white; border: none; border-radius: 10px; padding: 10px;
}}
QPushButton#logout:hover {{ background: rgba(255,255,255,0.25); }}

/* ---------- Headers & cards ---------- */
QLabel#pageTitle {{ font-size: 22px; font-weight: bold; color: {GRAY_900}; }}
QLabel#pageSub {{ color: {GRAY_500}; font-size: 13px; }}
QLabel#sectionTitle {{ font-size: 15px; font-weight: bold; color: {PURPLE_DARK}; }}
QFrame#card {{ background: {WHITE}; border: 1px solid {GRAY_300}; border-radius: 14px; }}
QLabel#cardValue {{ font-size: 26px; font-weight: bold; }}
QLabel#cardLabel {{ color: {GRAY_500}; font-size: 12px; }}
QLabel#info {{ background: {PURPLE_LIGHT}; color: {PURPLE_DARK}; border-radius: 10px; padding: 8px 14px; font-weight: bold; }}

/* ---------- Buttons ---------- */
QPushButton {{
    background: {BLUE}; color: white; border: none; border-radius: 9px;
    padding: 9px 18px; font-weight: bold;
}}
QPushButton:hover {{ background: {BLUE_DARK}; }}
QPushButton:disabled {{ background: {GRAY_300}; color: {GRAY_500}; }}
QPushButton[kind="purple"] {{ background: {PURPLE}; }}
QPushButton[kind="purple"]:hover {{ background: {PURPLE_DARK}; }}
QPushButton[kind="gray"] {{ background: {GRAY_100}; color: {GRAY_700}; border: 1px solid {GRAY_300}; }}
QPushButton[kind="gray"]:hover {{ background: {GRAY_300}; }}
QPushButton[kind="danger"] {{ background: {WHITE}; color: {RED}; border: 1px solid {RED}; }}
QPushButton[kind="danger"]:hover {{ background: {RED}; color: white; }}

/* ---------- Inputs ---------- */
QLineEdit, QComboBox, QDateEdit, QTimeEdit {{
    background: {WHITE}; border: 1px solid {GRAY_300}; border-radius: 9px;
    padding: 8px 12px; min-height: 20px; selection-background-color: {PURPLE};
}}
QLineEdit:focus, QComboBox:focus, QDateEdit:focus, QTimeEdit:focus {{ border: 1.5px solid {PURPLE}; }}
QComboBox QAbstractItemView {{ background: white; selection-background-color: {PURPLE_LIGHT}; selection-color: {PURPLE_DARK}; }}
QCheckBox {{ spacing: 8px; }}
QCheckBox::indicator {{ width: 18px; height: 18px; border-radius: 5px; border: 1.5px solid {GRAY_500}; background: white; }}
QCheckBox::indicator:checked {{ background: {PURPLE}; border-color: {PURPLE}; }}

/* ---------- Tables ---------- */
QTableWidget {{
    background: {WHITE}; alternate-background-color: {BLUE_LIGHT}; border: 1px solid {GRAY_300};
    border-radius: 12px; gridline-color: transparent; selection-background-color: {PURPLE_LIGHT};
    selection-color: {PURPLE_DARK};
}}
QTableWidget::item {{ padding: 6px; border: none; }}
QHeaderView::section {{
    background: {BLUE_DARK}; color: white; padding: 10px; border: none; font-weight: bold;
}}
QScrollBar:vertical {{ background: transparent; width: 10px; }}
QScrollBar::handle:vertical {{ background: {GRAY_300}; border-radius: 5px; min-height: 30px; }}
QScrollBar::add-line, QScrollBar::sub-line {{ height: 0; width: 0; }}
QMessageBox {{ background: white; }}
"""
