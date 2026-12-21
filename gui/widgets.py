"""Shared UI widgets (reuse = consistent look)"""
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor
from PyQt5.QtWidgets import (QFrame, QHeaderView, QLabel, QPushButton,
                             QTableWidget, QTableWidgetItem, QAbstractItemView,
                             QVBoxLayout, QWidget, QMessageBox)
from gui import styles as st


class BasePage(QWidget):
    """Every page must implement refresh() to reload its data when opened."""
    def refresh(self):
        pass


def page_header(title, subtitle=""):
    box = QVBoxLayout()
    t = QLabel(title); t.setObjectName("pageTitle")
    box.addWidget(t)
    if subtitle:
        s = QLabel(subtitle); s.setObjectName("pageSub")
        box.addWidget(s)
    return box


def make_button(text, kind="blue", slot=None):
    b = QPushButton(text)
    b.setCursor(Qt.PointingHandCursor)
    if kind != "blue":
        b.setProperty("kind", kind)
    if slot:
        b.clicked.connect(slot)
    return b


class StatCard(QFrame):
    def __init__(self, label, color=st.BLUE):
        super().__init__()
        self.setObjectName("card")
        lay = QVBoxLayout(self)
        lay.setContentsMargins(18, 14, 18, 14)
        self.value = QLabel("—"); self.value.setObjectName("cardValue")
        self.value.setStyleSheet(f"color: {color};")
        self.label = QLabel(label); self.label.setObjectName("cardLabel")
        self.note = QLabel(""); self.note.setObjectName("cardLabel")
        lay.addWidget(self.label); lay.addWidget(self.value); lay.addWidget(self.note)

    def set(self, value, note=""):
        self.value.setText(str(value)); self.note.setText(note)


def make_table(headers):
    t = QTableWidget(0, len(headers))
    t.setHorizontalHeaderLabels(headers)
    t.setEditTriggers(QAbstractItemView.NoEditTriggers)
    t.setSelectionBehavior(QAbstractItemView.SelectRows)
    t.setSelectionMode(QAbstractItemView.SingleSelection)
    t.setAlternatingRowColors(True)
    t.setShowGrid(False)
    t.setWordWrap(True)
    t.setTextElideMode(Qt.ElideNone)
    t.verticalHeader().setVisible(False)
    t.verticalHeader().setDefaultSectionSize(40)
    t.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
    return t


def fill_table(table, rows, ids=None, colors=None):
    """rows: list of lists. ids: row identifiers (stored in the first cell). colors: {(r,c): '#hex'}"""
    table.setRowCount(len(rows))
    for r, row in enumerate(rows):
        for c, val in enumerate(row):
            item = QTableWidgetItem("" if val is None else str(val))
            item.setTextAlignment(Qt.AlignCenter)
            if ids is not None and c == 0:
                item.setData(Qt.UserRole, ids[r])
            if colors and (r, c) in colors:
                item.setForeground(QColor(colors[(r, c)]))
                f = item.font(); f.setBold(True); item.setFont(f)
            item.setToolTip(item.text())
            table.setItem(r, c, item)
    table.resizeRowsToContents()
    for r in range(table.rowCount()):
        table.setRowHeight(r, max(40, table.rowHeight(r) + 8))


def selected_id(table):
    row = table.currentRow()
    if row < 0:
        return None
    return table.item(row, 0).data(Qt.UserRole)


def show_error(parent, message):
    QMessageBox.warning(parent, "Warning", str(message))


def confirm(parent, message):
    box = QMessageBox(QMessageBox.Question, "Confirm", message,
                      QMessageBox.Yes | QMessageBox.No, parent)
    box.button(QMessageBox.Yes).setText("Yes")
    box.button(QMessageBox.No).setText("No")
    return box.exec_() == QMessageBox.Yes
