from PySide2 import QtWidgets
import mysql.connector
from sql_workspace import config
from sql_area.sql_dialog import InsertDataDialog

class SqlArea(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        self.tab_widget1 = QtWidgets.QTabWidget()
        self.insert = QtWidgets.QPushButton("Insert")
        layout.addWidget(self.insert)
        self.tab_widget1.setTabsClosable(True)
        self.tab_widget1.tabCloseRequested.connect(self.closeTab)

        tab_widget2 = QtWidgets.QTabWidget()

        tab2_1 = QtWidgets.QLabel("Tab 1")
        tab2_2 = QtWidgets.QLabel("Tab 2")
        tab_widget2.addTab(tab2_1, "Tab 1")
        tab_widget2.addTab(tab2_2, "Tab 2")

        layout.addWidget(self.tab_widget1)
        layout.addWidget(tab_widget2)
        self.insert.clicked.connect(self.insertData)

    def onClicked(self, table, database):
        tab_names = []
        for index in range(self.tab_widget1.count()):
            tab_name = self.tab_widget1.tabText(index)
            tab_names.append(tab_name)

        datatable = database + "/" + table
        if datatable not in tab_names:

            self.database = database
            self.table = table
            myconfig = config.load_config("myconfig.json")

            connection = mysql.connector.connect(
                host=myconfig["host"],
                user=myconfig["user"],
                password=myconfig["password"],
                db=database
            )
            cursor = connection.cursor()
            query = "SELECT * FROM " + table
            cursor.execute(query)
            table_data = cursor.fetchall()
            column_names = [desc[0] for desc in cursor.description]
            cursor.close()
            connection.close()
            table_widget = QtWidgets.QTableWidget(self)
            data = table_data

            table_widget = QtWidgets.QTableWidget(self)
            data = table_data

            table_widget.setColumnCount(len(column_names))
            table_widget.setHorizontalHeaderLabels(column_names)
            table_widget.setSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)  # Set size policy

            table_widget.setRowCount(len(data))
            for row_index, row_data in enumerate(data):
                for col_index, cell_value in enumerate(row_data):
                    item = QtWidgets.QTableWidgetItem(str(cell_value))
                    table_widget.setItem(row_index, col_index, item)

            # Set table widget to stretch horizontally
            table_widget.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)

            self.tab_widget1.addTab(table_widget, database + "/" + table)
            self.tab_widget1.setCurrentWidget(table_widget)

    def insertData(self):
        table = self.table
        database = self.database
        self.dialog = InsertDataDialog(self.database, self.table)
        if self.dialog.exec_() == QtWidgets.QDialog.Accepted:
            # Dialog was accepted
            self.onClicked(table, database)
            print("Data insertion successful!")
        else:
            # Dialog was rejected or closed
            print("Data insertion canceled.")


    def insertData(self):
        table = self.table
        database = self.database
        self.dialog = InsertDataDialog(self.database, self.table)
        if self.dialog.exec_() == QtWidgets.QDialog.Accepted:
            # Dialog was accepted
            self.onClicked(table, database)
            print("Data insertion successful!")
        else:
            # Dialog was rejected or closed
            print("Data insertion canceled.")


    def closeTab(self, index):
        self.tab_widget1.removeTab(index)
