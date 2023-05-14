from PySide2.QtWidgets import QTableView, QVBoxLayout, QWidget
from PySide2.QtWidgets import QApplication, QMainWindow, QTableView, QVBoxLayout, QWidget
from PySide2.QtCore import Qt, QAbstractTableModel
from PySide2.QtSql import QSqlQueryModel
import sys
import mysql.connector


class TableWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.table_view = QTableView()
        self.model = None

        layout = QVBoxLayout()
        layout.addWidget(self.table_view)
        self.setLayout(layout)

    def set_table_data(self, data, header_data):
        self.model = QSqlQueryModel(data, header_data)
        self.table_view.setModel(self.model)

        self.table_view.setEditTriggers(QTableView.NoEditTriggers)  # Disable editing
        self.table_view.setSelectionBehavior(QTableView.SelectRows)  # Select entire rows
        self.table_view.horizontalHeader().setSectionResizeMode(QTableView.Stretch)  # Stretch columns to fit the view