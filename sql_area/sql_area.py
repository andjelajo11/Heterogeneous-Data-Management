from PySide2 import QtWidgets
import mysql.connector

class SqlArea(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

      
        # Create a vertical layout for this widget
        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(0,0,0,0)
        layout.setSpacing(0)
        # Create the first tab widget
        self.tab_widget1 = QtWidgets.QTabWidget()

        self.tab_widget1.setTabsClosable(True)
        self.tab_widget1.tabCloseRequested.connect(self.closeTab)

        # Create the second tab widget
        tab_widget2 = QtWidgets.QTabWidget()

        # Create and add tabs to the second tab widget
        tab2_1 = QtWidgets.QLabel("Tab 1")
        tab2_2 = QtWidgets.QLabel("Tab 2")
        tab_widget2.addTab(tab2_1, "Tab 1")
        tab_widget2.addTab(tab2_2, "Tab 2")

        # Add the tab widgets to the layout
        layout.addWidget(self.tab_widget1)
        layout.addWidget(tab_widget2)


        
    def onClicked(self, table, database):
        connection = mysql.connector.connect(
            host="localhost",  # Replace with your MySQL server hostname
            user="root",  # Replace with your MySQL username
            password="root",  # Replace with your MySQL password
            database= database  # Replace with your database name
        )
        cursor = connection.cursor()
        query = "SELECT * FROM " + table  # Replace with your table name
        cursor.execute(query)
        table_data = cursor.fetchall()
        column_names = [desc[0] for desc in cursor.description]
        cursor.close()
        connection.close()
        table_widget = QtWidgets.QTableWidget(self)
        data = table_data

        table_widget.setColumnCount(len(column_names))
        table_widget.setHorizontalHeaderLabels(column_names)
        
        table_widget.setRowCount(len(data))
        for row_index, row_data in enumerate(data):
            for col_index, cell_value in enumerate(row_data):
                item = QtWidgets.QTableWidgetItem(str(cell_value))
                table_widget.setItem(row_index, col_index, item)

        self.tab_widget1.addTab(table_widget, str(table))
        self.tab_widget1.setCurrentWidget(table_widget)

    def closeTab(self, index):
        self.tab_widget1.removeTab(index)
