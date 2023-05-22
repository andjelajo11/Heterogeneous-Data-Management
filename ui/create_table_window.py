import sys
from PySide2.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QComboBox, QPushButton, QCheckBox, QMessageBox
import mysql.connector
import json

class CreateTableWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Create Table")
        self.layout = QVBoxLayout()
        self.column_layouts = []
        self.create_widgets()
        self.setLayout(self.layout)

    def create_widgets(self):
        self.table_name_label = QLabel("Table Name:")
        self.table_name_edit = QLineEdit()
        self.layout.addWidget(self.table_name_label)
        self.layout.addWidget(self.table_name_edit)

        self.column_layout = QVBoxLayout()
        self.add_column_button = QPushButton("Add Column")
        self.add_column_button.clicked.connect(self.add_column)
        self.column_layout.addWidget(self.add_column_button)
        self.layout.addLayout(self.column_layout)

        self.create_button = QPushButton("Create")
        self.create_button.clicked.connect(self.create_table)
        self.layout.addWidget(self.create_button)

    def add_column(self):
        column_layout = QHBoxLayout()
        column_name_edit = QLineEdit()
        column_type_combo = QComboBox()
        column_type_combo.addItems(["INT", "VARCHAR(255)", "DATE", "FLOAT", "BOOLEAN"])
        primary_key_checkbox = QCheckBox("Primary Key")
        not_null_checkbox = QCheckBox("Not Null")
        column_layout.addWidget(column_name_edit)
        column_layout.addWidget(column_type_combo)
        column_layout.addWidget(primary_key_checkbox)
        column_layout.addWidget(not_null_checkbox)
        self.column_layouts.append((column_layout, primary_key_checkbox, not_null_checkbox))
        self.column_layout.insertLayout(self.column_layout.count() - 1, column_layout)

    def create_table(self):
        table_name = self.table_name_edit.text()
        if not table_name:
            QMessageBox.warning(self, "Error", "Please enter a table name.")
            return

        if len(self.column_layouts) == 0:
            QMessageBox.warning(self, "Error", "Please add at least one column.")
            return

        create_table_query = f"CREATE TABLE {table_name} ("

        primary_key_columns = []
        for layout, primary_key_checkbox, _ in self.column_layouts:
            column_name = layout.itemAt(0).widget().text()
            column_type = layout.itemAt(1).widget().currentText()
            is_primary_key = primary_key_checkbox.isChecked()
            not_null_checkbox = layout.itemAt(3).widget()
            is_not_null = not_null_checkbox.isChecked()

            create_table_query += f"{column_name} {column_type}"

            if is_primary_key:
                primary_key_columns.append(column_name)

            if is_not_null:
                create_table_query += " NOT NULL"

            create_table_query += ", "

        if primary_key_columns:
            create_table_query += f"PRIMARY KEY ({', '.join(primary_key_columns)}), "
        else:
            QMessageBox.warning(self, "Error", "Please add at least one primary key column.")
            return

        create_table_query = create_table_query.rstrip(", ") + ")"

        try:
            myconfig = self.load_config("myconfig.json")
            cnx = mysql.connector.connect(
                host=myconfig["host"],
                user=myconfig["user"],
                password=myconfig["password"],
                db="polyinfo"
            )

            cursor = cnx.cursor()
            cursor.execute(create_table_query)

            cnx.commit()
            cnx.close()

            QMessageBox.information(self, "Success", "Table created successfully.")
            self.close()
            
        except mysql.connector.Error as error:
            QMessageBox.critical(self, "Error", str(error))

    def load_config(self, path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

#TODO: Add this class in Astah
def main():
    app = QApplication(sys.argv)
    window = CreateTableWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
