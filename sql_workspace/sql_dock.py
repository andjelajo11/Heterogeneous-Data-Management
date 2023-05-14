from PySide2 import QtWidgets, QtCore, QtGui
import mysql.connector
from sql_area.sql_area import SqlArea

class SqlDockWidget(QtWidgets.QDockWidget):
    clicked = QtCore.Signal(str, str)
    
    def __init__(self, title, area):
        super().__init__(title)
        self.setFeatures(QtWidgets.QDockWidget.NoDockWidgetFeatures)
        self.sql_area = area

        self.central_widget = QtWidgets.QWidget(self)
        self.setWidget(self.central_widget)

        self.vertical_layout = QtWidgets.QVBoxLayout()
        self.vertical_layout.setContentsMargins(0, 0, 0, 0)
        self.central_widget.setLayout(self.vertical_layout)


        self.getAllDatabasesButton = QtWidgets.QPushButton("Get All Databases", self.central_widget)
        self.vertical_layout.addWidget(self.getAllDatabasesButton)

        self.treeview = QtWidgets.QTreeView()
        self.treeview.setSelectionMode(QtWidgets.QAbstractItemView.ExtendedSelection)
        self.vertical_layout.addWidget(self.treeview)


        self.getAllDatabasesButton.clicked.connect(self.load_databases)

    def load_databases(self):
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root"
        )

        # Retrieve all databases
        cursor = connection.cursor()
        cursor.execute("SHOW DATABASES")
        databases = cursor.fetchall()

        # Create the treeview model
        model = QtGui.QStandardItemModel()
        model.setHorizontalHeaderLabels(['Databases'])

        # Iterate over the databases
        for db in databases:
            db_name = db[0]
            db_item = QtGui.QStandardItem(db_name)

            # Retrieve all tables in the current database
            cursor.execute(f"USE {db_name}")
            cursor.execute("SHOW TABLES")
            tables = cursor.fetchall()

            # Iterate over the tables
            for table in tables:
                table_name = table[0]
                table_item = QtGui.QStandardItem(table_name)
                db_item.appendRow(table_item)

            model.appendRow(db_item)

        # Close the database connection
        cursor.close()
        connection.close()
        self.treeview.setModel(model)
        self.treeview.clicked.connect(self.treeClicked)

    def treeClicked(self, index):
        
        for i in self.treeview.selectedIndexes():
            table = i.data()
        for i in self.treeview.selectedIndexes():
            database = i.parent().data()
        self.sql_area.onClicked(table, database)


        




        # myconfig = config.load_config("myconfig.json")
        # mysql_functions.connection(myconfig["host"], myconfig["user"], myconfig["password"])
        # columns = ["Database Name"]
        # data = [db for db in mysql_functions.show_databases()]
        # num_rows = len(data)
        # num_cols = len(columns)

        # self.table_widget.setRowCount(num_rows)
        # self.table_widget.setColumnCount(num_cols)

        # self.table_widget.setHorizontalHeaderLabels(columns)

        # for row in range(num_rows):
        #     for column in range(num_cols):
        #         self.table_widget.setItem(row, column, QtWidgets.QTableWidgetItem((str(data[row][column])))) 

        # # Promena rasporeda dugmeta i tabele
        # self.vertical_layout.removeWidget(self.table_widget)
        # self.vertical_layout.removeWidget(self.getAllDatabasesButton)

        # self.vertical_layout.addWidget(self.getAllDatabasesButton)
        # self.vertical_layout.addWidget(self.table_widget)