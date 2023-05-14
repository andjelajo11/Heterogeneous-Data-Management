from PySide2 import QtWidgets
import mysql.connector

class DatabaseSelectionDialog(QtWidgets.QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Database Selection")

        # Create a layout for the dialog
        layout = QtWidgets.QVBoxLayout(self)

        # Create a combo box for the database selection
        self.database_combo = QtWidgets.QComboBox()

        # Load databases from the host
        self.loadDatabases()

        # Create a button to accept the selection
        self.ok_button = QtWidgets.QPushButton("OK")
        self.ok_button.clicked.connect(self.accept)
        label = QtWidgets.QLabel()
        label.setText("Odaberite bazu podataka:")
        # Add the combo box and button to the layout
        layout.addWidget(label)
        layout.addWidget(self.database_combo)
        layout.addWidget(self.ok_button)

        self.setLayout(layout)

    def loadDatabases(self):
        # Clear the combo box
        self.database_combo.clear()

        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root"
        )
        cursor = connection.cursor()

        # Execute the query to get the list of databases
        cursor.execute("SHOW DATABASES")

        # Fetch all database names
        databases = cursor.fetchall()

        # Add the database names to the combo box
        for database in databases:
            self.database_combo.addItem(database[0])

        # Close the cursor and connection
        cursor.close()
        connection.close()
    
    def selectedDatabase(self):
        # Return the selected database from the combo box
        return self.database_combo.currentText()
