from PySide2.QtWidgets import QApplication, QDialog, QFormLayout, QLineEdit, QPushButton
from PySide2 import QtGui
from sql_workspace import config
import mysql.connector

class InsertDataDialog(QDialog):
    def __init__(self, database, table, parent=None):
        super().__init__(parent)

        self.database = database
        self.table = table
        self.columns = self.get_table_columns(database, table)
        self.data = {}

        self.setWindowTitle("Insert Data")
        self.setWindowIcon(QtGui.QIcon("resources/icons/app-icon2.png"))
        layout = QFormLayout()
        self.line_edits = []

        for column in self.columns:
            line_edit = QLineEdit()
            layout.addRow(column, line_edit)
            self.line_edits.append(line_edit)

        submit_button = QPushButton("Submit")
        submit_button.clicked.connect(self.submit_data)
        layout.addRow(submit_button)
        self.setLayout(layout)

    def submit_data(self):
        for index, column in enumerate(self.columns):
            line_edit = self.line_edits[index]
            value = line_edit.text().strip()
            if not value:
                line_edit.setStyleSheet("border: 1px solid red;")
                return
            self.data[column] = value

        self.insert_data()

    def insert_data(self):
        myconfig = config.load_config("myconfig.json")
        conn = mysql.connector.connect(
            host=myconfig["host"],
            user=myconfig["user"],
            password=myconfig["password"],
            db=self.database
        )
        cursor = conn.cursor()

        columns = ', '.join(self.data.keys())
        values = ', '.join(['%s'] * len(self.data.values()))

        query = f"INSERT INTO {self.table} ({columns}) VALUES ({values})"
        data_values = tuple(self.data.values())

        cursor.execute(query, data_values)
        conn.commit()

        cursor.close()
        conn.close()

        self.accept()

    
    def get_table_columns(self, database, table):
        myconfig = config.load_config("myconfig.json")
        conn = mysql.connector.connect(
            host=myconfig["host"],
            user=myconfig["user"],
            password=myconfig["password"],
            db=database
        )
        cursor = conn.cursor()
        
        # Execute query to get column information
        query = f"DESCRIBE {table}"
        cursor.execute(query)
        
        # Fetch column names
        columns = [column[0] for column in cursor.fetchall()]
        
        cursor.close()
        conn.close()
        
        return columns