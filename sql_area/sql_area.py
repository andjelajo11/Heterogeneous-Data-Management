from PySide2 import QtWidgets
import mysql.connector
from sql_workspace import config
from sql_area.sql_insert_dialog import InsertDataDialog

class SqlArea(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
 
        self.insert = QtWidgets.QPushButton("Insert")
        layout.addWidget(self.insert)

        self.delete = QtWidgets.QPushButton("Delete")
        layout.addWidget(self.delete)

        self.tab_widget1 = QtWidgets.QTabWidget()
        self.tab_widget1.setTabsClosable(True)
        self.tab_widget1.tabCloseRequested.connect(self.closeTab)
        layout.addWidget(self.tab_widget1)


        self.insertChild = QtWidgets.QPushButton("Insert")
        layout.addWidget(self.insertChild)

        self.deleteChild = QtWidgets.QPushButton("Delete")
        layout.addWidget(self.deleteChild)
        self.tab_widget2 = QtWidgets.QTabWidget()

        
        
        layout.addWidget(self.tab_widget2)
        self.tab_widget1.currentChanged.connect(self.tabChanged)
        self.insert.clicked.connect(self.insertData)
        self.delete.clicked.connect(self.deleteData)
        self.insertChild.clicked.connect(self.insertChildData)
        self.deleteChild.clicked.connect(self.deleteChildData)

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
            

            table_widget.setColumnCount(len(column_names))
            table_widget.setHorizontalHeaderLabels(column_names)
            table_widget.setSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)  

            table_widget.setRowCount(len(data))
            for row_index, row_data in enumerate(data):
                for col_index, cell_value in enumerate(row_data):
                    item = QtWidgets.QTableWidgetItem(str(cell_value))
                    table_widget.setItem(row_index, col_index, item)

            table_widget.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)

        self.tab_widget1.addTab(table_widget, database + "/" + table)
        self.tab_widget1.setCurrentWidget(table_widget)
            

    def close_table_tab_by_name(self, table_name):
        for index in range(self.tab_widget1.count()):
            tab_name = self.tab_widget1.tabText(index)
            if tab_name == table_name:
                self.tab_widget1.removeTab(index)
                
    #TODO: Kada se zatvori tab baze, teba zatvoriti sve tabove tabela iz te baze 
    def close_all_table_tabs_by_database_name(self, database_name):
        tab_index_list = []
        for index in range(self.tab_widget1.count()):
            tab_name = self.tab_widget1.tabText(index)
            if database_name in tab_name:
                tab_index_list.append(index)
                
        for index in tab_index_list:
            self.tab_widget1.removeTab(index)
           

    def tabChanged(self):
        self.tab_widget2.clear()
        string = self.tab_widget1.tabText(self.tab_widget1.currentIndex())
        database, table = string.split('/')

        myconfig = config.load_config("myconfig.json")
        connection = mysql.connector.connect(
            host=myconfig["host"],
            user=myconfig["user"],
            password=myconfig["password"],
            db=database
        )
        cursor = connection.cursor()
        query = "SELECT VezTKod FROM vezanetabele WHERE OsnTKodIme = %s"
        cursor.execute(query, (table,))
        connected_tables = cursor.fetchall()
        cursor.close()
        connection.close()

        for connected_table in connected_tables:
            connected_table_name = connected_table[0]
            self.openTable(connected_table_name, self.database, self.tab_widget2)

    def openTable(self, table, database, tab_widget):      
        tab_names = [tab_widget.tabText(index) for index in range(tab_widget.count())]
        datatable = database + "/" + table

        if datatable not in tab_names:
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

            table_widget.setColumnCount(len(column_names))
            table_widget.setHorizontalHeaderLabels(column_names)
            table_widget.setSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)

            table_widget.setRowCount(len(data))
            for row_index, row_data in enumerate(data):
                for col_index, cell_value in enumerate(row_data):
                    item = QtWidgets.QTableWidgetItem(str(cell_value))
                    table_widget.setItem(row_index, col_index, item)

            table_widget.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)

            tab_widget.addTab(table_widget, datatable)
            tab_widget.setCurrentWidget(table_widget)


    def insertData(self):
        string = self.tab_widget1.tabText(self.tab_widget1.currentIndex())
        database, table = string.split('/')
        
        self.dialog = InsertDataDialog(database, table)
        if self.dialog.exec_() == QtWidgets.QDialog.Accepted:
            self.refreshData(table, database, self.tab_widget1)
            print("Data insertion successful!")
        else:
            print("Data insertion canceled.")

    
    def deleteData(self):
        print("test")
        string = self.tab_widget1.tabText(self.tab_widget1.currentIndex())
        database, table = string.split('/')
        self.table_widget = self.tab_widget1.currentWidget()
        myconfig = config.load_config("myconfig.json")
        conn = mysql.connector.connect(
            host=myconfig["host"],
            user=myconfig["user"],
            password=myconfig["password"],
            db=self.database
        )
        cursor = conn.cursor()

        columns = self.get_column_names(table)

        selected_items = self.table_widget.selectedItems()

        if selected_items:
            row = selected_items[0].row()
            row_values = []
            for column in range(self.table_widget.columnCount()):
                item = self.table_widget.item(row, column)
                row_values.append(item.text())

            conditions = []
            for column_name in columns:
                conditions.append(f"{column_name} = %s")

            conditions_str = " AND ".join(conditions)
            query = f"DELETE FROM {self.table} WHERE {conditions_str}"
            cursor.execute(query, tuple(row_values))

        conn.commit()
        cursor.close()
        conn.close()
        self.refreshData(table, database, self.tab_widget1)




    def insertChildData(self):
        string = self.tab_widget2.tabText(self.tab_widget2.currentIndex())
        database, table = string.split('/')
        
        self.dialog = InsertDataDialog(database, table)
        if self.dialog.exec_() == QtWidgets.QDialog.Accepted:
            self.refreshData(table, database, self.tab_widget2)
            print("Data insertion successful!")
        else:
            print("Data insertion canceled.")

    
    def deleteChildData(self):
        print("test")
        string = self.tab_widget2.tabText(self.tab_widget2.currentIndex())
        database, table = string.split('/')
        self.table_widget = self.tab_widget2.currentWidget()
        myconfig = config.load_config("myconfig.json")
        conn = mysql.connector.connect(
            host=myconfig["host"],
            user=myconfig["user"],
            password=myconfig["password"],
            db=self.database
        )
        cursor = conn.cursor()

        columns = self.get_column_names(table)

        selected_items = self.table_widget.selectedItems()

        if selected_items:
            row = selected_items[0].row()
            row_values = []
            for column in range(self.table_widget.columnCount()):
                item = self.table_widget.item(row, column)
                row_values.append(item.text())

            conditions = []
            for column_name in columns:
                conditions.append(f"{column_name} = %s")

            conditions_str = " AND ".join(conditions)
            query = f"DELETE FROM {table} WHERE {conditions_str}"
            cursor.execute(query, tuple(row_values))

        conn.commit()
        cursor.close()
        conn.close()
        self.refreshData(table, database, self.tab_widget2)

    


    def get_column_names(self, table):
        myconfig = config.load_config("myconfig.json")
        conn = mysql.connector.connect(
            host=myconfig["host"],
            user=myconfig["user"],
            password=myconfig["password"],
            db=self.database
        )
        cursor = conn.cursor()

        query = f"SHOW COLUMNS FROM {table}"
        cursor.execute(query)

        column_names = [column[0] for column in cursor.fetchall()]

        cursor.close()
        conn.close()

        return column_names



    def refreshData(self, table, database, tab_widget):
        table_widget = tab_widget.currentWidget()

        if isinstance(table_widget, QtWidgets.QTableWidget):
            table_widget.clearContents()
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

            data = table_data

            table_widget.setColumnCount(len(column_names))
            table_widget.setHorizontalHeaderLabels(column_names)
            table_widget.setSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding) 

            table_widget.setRowCount(len(data))
            for row_index, row_data in enumerate(data):
                for col_index, cell_value in enumerate(row_data):
                    item = QtWidgets.QTableWidgetItem(str(cell_value))
                    table_widget.setItem(row_index, col_index, item)

            table_widget.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)

    def closeTab(self, index):
        self.tab_widget1.removeTab(index)
