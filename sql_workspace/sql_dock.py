import os
from PySide2 import QtWidgets, QtCore
from sql_workspace import config
from sql_workspace import mysql_functions

class SqlDockWidget(QtWidgets.QDockWidget):
    clicked = QtCore.Signal(str, str)
    
    def __init__(self, title):
        super().__init__(title)
        self.setFeatures(QtWidgets.QDockWidget.NoDockWidgetFeatures)

        self.central_widget = QtWidgets.QWidget(self)
        self.setWidget(self.central_widget)

        self.vertical_layout = QtWidgets.QVBoxLayout(self.central_widget)
        self.vertical_layout.setContentsMargins(0, 0, 0, 0)

        self.getAllDatabasesButton = QtWidgets.QPushButton("Get All Databases", self.central_widget)
        self.vertical_layout.addWidget(self.getAllDatabasesButton)

        self.table_widget = QtWidgets.QTableWidget(self.central_widget)
        self.vertical_layout.addWidget(self.table_widget)

        self.getAllDatabasesButton.clicked.connect(self.load_databases)

    def load_databases(self):
        myconfig = config.load_config("myconfig.json")
        mysql_functions.connection(myconfig["host"], myconfig["user"], myconfig["password"])
        columns = ["Database Name"]
        data = [db for db in mysql_functions.show_databases()]
        num_rows = len(data)
        num_cols = len(columns)

        self.table_widget.setRowCount(num_rows)
        self.table_widget.setColumnCount(num_cols)

        self.table_widget.setHorizontalHeaderLabels(columns)

        for row in range(num_rows):
            for column in range(num_cols):
                self.table_widget.setItem(row, column, QtWidgets.QTableWidgetItem((str(data[row][column])))) 

        # Promena rasporeda dugmeta i tabele
        self.vertical_layout.removeWidget(self.table_widget)
        self.vertical_layout.removeWidget(self.getAllDatabasesButton)

        self.vertical_layout.addWidget(self.getAllDatabasesButton)
        self.vertical_layout.addWidget(self.table_widget)