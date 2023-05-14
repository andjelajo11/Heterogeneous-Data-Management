from PySide2 import QtWidgets, QtCore, QtGui
import mysql.connector
from sql_area.sql_area import SqlArea
from sql_workspace.dialog import DatabaseSelectionDialog

class SqlDockWidget(QtWidgets.QDockWidget):
    id = 0
    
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

        self.tabWidget = QtWidgets.QTabWidget()
        self.vertical_layout.addWidget(self.tabWidget)
        self.recnik = {}

        self.getAllDatabasesButton.clicked.connect(self.openDialog)

    def openDialog(self):
        dialog = DatabaseSelectionDialog()
        if dialog.exec_() == QtWidgets.QDialog.Accepted:
            # Get the selected database from the dialog
            self.selected_database = dialog.selectedDatabase()
            self.loadTables()



    

    def loadTables(self):
        

        self.tree_view = QtWidgets.QTreeView()
        self.tree_view.setHeaderHidden(True)
        self.tree_model = QtGui.QStandardItemModel()
        root_item = self.tree_model.invisibleRootItem()
        self.tree_view.setModel(self.tree_model)
        self.tabWidget.addTab(self.tree_view, self.selected_database)
        self.tabWidget.setCurrentWidget(self.tree_view)

        # Add the QTreeView to the layout


        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            db = self.selected_database
        )
        cursor = connection.cursor()
        cursor.execute("SHOW TABLES")

            # Fetch all table names
        tables = cursor.fetchall()

        # Create a root item for the tree model
        

        # Add each table name as a child item to the root item
        for table in tables:
            table_name = table[0]
            item = QtGui.QStandardItem(table_name)
            root_item.appendRow(item)

        # Close the cursor and connection
        cursor.close()
        connection.close()

        self.recnik[self.id] = self.tree_view
        self.id += 1
        for index, self.tree_view in self.recnik.items():
            self.tree_view.clicked.connect(lambda: self.treeClicked(index))

    def treeClicked(self, index):
        
        tree_view = self.recnik[index]
        for i in tree_view.selectedIndexes():
            table = i.data()
        self.sql_area.onClicked(table, self.selected_database)
        tree_view.clearSelection()


        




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