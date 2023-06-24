from PySide2 import QtWidgets
from PySide2.QtGui import QIcon
import mysql.connector
from sql_workspace import config
from sql_area.sql_insert_dialog import InsertDataDialog

class SqlArea(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self.toolBar = QtWidgets.QToolBar()

        self.up = QtWidgets.QAction(QIcon("resources/icons/up.png"),"Up", layout)
        self.down = QtWidgets.QAction(QIcon("resources/icons/down.png"),"Down", layout)
        self.top = QtWidgets.QAction(QIcon("resources/icons/top.png"),"First", layout)
        self.bottom = QtWidgets.QAction(QIcon("resources/icons/bottom.png"),"Last", layout)
        self.delete = QtWidgets.QAction(QIcon("resources/icons/kanta.png"),"Delete", layout)
        self.insert = QtWidgets.QAction(QIcon("resources/icons/new-page.png"),"New Page", layout)

        self.toolBar.addAction(self.up)
        self.toolBar.addAction(self.down)
        self.toolBar.addAction(self.top)
        self.toolBar.addAction(self.bottom)
        self.toolBar.addAction(self.delete)
        self.toolBar.addAction(self.insert)

        layout.addWidget(self.toolBar)
        


        self.toolBarChild = QtWidgets.QToolBar()

        self.upChild = QtWidgets.QAction(QIcon("resources/icons/up.png"),"Up", layout)
        self.downChild = QtWidgets.QAction(QIcon("resources/icons/down.png"),"Down", layout)
        self.topChild = QtWidgets.QAction(QIcon("resources/icons/top.png"),"First", layout)
        self.bottomChild = QtWidgets.QAction(QIcon("resources/icons/bottom.png"),"Last", layout)
        self.deleteChild = QtWidgets.QAction(QIcon("resources/icons/kanta.png"),"Delete", layout)
        self.insertChild = QtWidgets.QAction(QIcon("resources/icons/new-page.png"),"New Page", layout)

        self.toolBarChild.addAction(self.upChild)
        self.toolBarChild.addAction(self.downChild)
        self.toolBarChild.addAction(self.topChild)
        self.toolBarChild.addAction(self.bottomChild)
        self.toolBarChild.addAction(self.deleteChild)
        self.toolBarChild.addAction(self.insertChild)

        layout.addWidget(self.toolBarChild)

        self.tab_widget1 = QtWidgets.QTabWidget()
        self.tab_widget1.setTabsClosable(True)
        self.tab_widget1.tabCloseRequested.connect(self.closeTab)
        layout.addWidget(self.tab_widget1)



        layout.addWidget(self.toolBarChild)

        self.tab_widget2 = QtWidgets.QTabWidget()

        
        
        layout.addWidget(self.tab_widget2)
        self.tab_widget1.currentChanged.connect(self.tabChanged)
        self.insert.triggered.connect(self.insertData)
        self.delete.triggered.connect(self.deleteData)  
        self.down.triggered.connect(self.moveSelectionDown)
        self.up.triggered.connect(self.moveSelectionUp)
        self.bottom.triggered.connect(self.moveSelectionBottom)
        self.top.triggered.connect(self.moveSelectionTop)


        self.insertChild.triggered.connect(self.insertChildData)
        self.deleteChild.triggered.connect(self.deleteChildData)  
        self.downChild.triggered.connect(self.moveChildSelectionDown)
        self.upChild.triggered.connect(self.moveChildSelectionUp)
        self.bottomChild.triggered.connect(self.moveChildSelectionBottom)
        self.topChild.triggered.connect(self.moveChildSelectionTop)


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
            cursor = connection.cursor(buffered=True)
            query = "SELECT * FROM " + table
            cursor.execute(query)
            table_data = cursor.fetchall()
            column_names = [desc[0] for desc in cursor.description]



            query = "SELECT ime_tabele FROM metapodaci WHERE kodno_ime_tabele = %s"
            cursor.execute(query, (table,))

            result = cursor.fetchone()
            cursor.close()
            connection.close()
            table_widget = QtWidgets.QTableWidget(self)
            table_widget.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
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

        table_widget.selectRow(4)
        table_widget.itemSelectionChanged.connect(self.tabChanged)
        self.tab_widget1.addTab(table_widget, database + "/" + result[0])

        self.tab_widget1.setCurrentWidget(table_widget)
        
            

    def close_table_tab_by_name(self, table_name):
        for index in range(self.tab_widget1.count()):
            tab_name = self.tab_widget1.tabText(index)
            if tab_name == table_name:
                self.tab_widget1.removeTab(index)
                
    #TODO: Kada se zatvori tab baze, teba zatvoriti sve tabove tabela iz te baze 
    def close_all_table_tabs_by_database_name(self, database_name):
        for index in range(self.tab_widget1.count() - 1, -1, -1):
            tab_name = self.tab_widget1.tabText(index)
            if database_name in tab_name:
                self.tab_widget1.removeTab(index)
           

    def tabChanged(self):
        self.tab_widget2.clear()
        string = self.tab_widget1.tabText(self.tab_widget1.currentIndex())
        database, t = string.split('/')


        table = t.lower().replace(" ", "_")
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
            self.openTable(table, connected_table_name, self.database, self.tab_widget2)






    def openTable(self, parent_table, table, database, tab_widget):      
        tab_names = [tab_widget.tabText(index) for index in range(tab_widget.count())]
        myconfig = config.load_config("myconfig.json")
        connection = mysql.connector.connect(
                host=myconfig["host"],
                user=myconfig["user"],
                password=myconfig["password"],
                db=database
            )
        cursor = connection.cursor(buffered=True)
        table_widget2 = self.tab_widget1.currentWidget()

        for i in table_widget2.selectedItems():
            item = i.text()            
            break
        
        column_name = self.getColumnFromSelectedItem(table_widget2)
        query = "SELECT VezaneKod from vezanetabele WHERE OsnTKodIme = %s AND VezTKod = %s"
        cursor.execute(query, (parent_table, table,))
        vezanekod = cursor.fetchone()


        query = "SELECT OsnvKod from vezanetabele WHERE OsnTKodIme = %s AND VezTKod = %s"
        cursor.execute(query, (parent_table, table,))
        osnvkod = cursor.fetchone()

        query = "SELECT {} from {} WHERE {}  = %s".format(osnvkod[0], parent_table, column_name)
        cursor.execute(query, (item,))
        x = cursor.fetchone()
        
        
        
        query = "SELECT ime_tabele FROM metapodaci WHERE kodno_ime_tabele = %s"
        cursor.execute(query, (table,))
        datatable = None
        result = cursor.fetchone()
        if result is not None:
            datatable = database + "/" + result[0]

        if datatable not in tab_names:
            if column_name is not None:
                query = "SELECT * FROM {} WHERE {} = %s".format(table, vezanekod[0])
                cursor.execute(query, x)
            else:
                query = "SELECT * FROM {}".format(table)
                cursor.execute(query)
            
            table_data = cursor.fetchall()
            column_names = [desc[0] for desc in cursor.description]


            
            cursor.close()
            connection.close()

            table_widget = QtWidgets.QTableWidget(self)
            table_widget.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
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
            if datatable is not None:
                tab_widget.addTab(table_widget, datatable)
                tab_widget.setCurrentWidget(table_widget)


    def insertData(self):
        string = self.tab_widget1.tabText(self.tab_widget1.currentIndex())
        database, t = string.split('/')
        table = t.lower().replace(" ", "_")
        
        self.dialog = InsertDataDialog(database, table)
        if self.dialog.exec_() == QtWidgets.QDialog.Accepted:
            self.refreshData(table, database, self.tab_widget1)
            print("Data insertion successful!")
        else:
            print("Data insertion canceled.")

    
    def deleteData(self):
        print("test")
        string = self.tab_widget1.tabText(self.tab_widget1.currentIndex())
        database, t = string.split('/')
        table = t.lower().replace(" ", "_")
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
        database, t = string.split('/')
        table = t.lower().replace(" ", "_")
        
        self.dialog = InsertDataDialog(database, table)
        if self.dialog.exec_() == QtWidgets.QDialog.Accepted:
            self.refreshData(table, database, self.tab_widget2)
            print("Data insertion successful!")
        else:
            print("Data insertion canceled.")

    
    def deleteChildData(self):
        print("test")
        string = self.tab_widget2.tabText(self.tab_widget2.currentIndex())
        database, t = string.split('/')
        table = t.lower().replace(" ", "_")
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



    def moveSelectionDown(self):
        table_widget = self.tab_widget1.currentWidget()
        selected_indexes = table_widget.selectedIndexes()
        
        if len(selected_indexes) == 0:
            table_widget.selectRow(0)
        else:
            current_row = selected_indexes[0].row()
            next_row = current_row + 1
            
            if next_row < table_widget.rowCount():
                table_widget.selectRow(next_row)

    
    def moveSelectionUp(self):
        table_widget = self.tab_widget1.currentWidget()
        selected_indexes = table_widget.selectedIndexes()
        
        if len(selected_indexes) == 0:
            table_widget.selectRow(0)
        else:
            current_row = selected_indexes[0].row()
            prev_row = current_row - 1
            

            table_widget.selectRow(prev_row)


    def moveSelectionBottom(self):
        table_widget = self.tab_widget1.currentWidget()
        
        
        last_row = table_widget.rowCount() - 1
            
        if last_row == table_widget.rowCount() - 1:
            table_widget.selectRow(last_row)

    
    def moveSelectionTop(self):
        table_widget = self.tab_widget1.currentWidget()
        
        table_widget.selectRow(0)





    
    def moveChildSelectionDown(self):
        table_widget = self.tab_widget2.currentWidget()
        selected_indexes = table_widget.selectedIndexes()
        
        if len(selected_indexes) == 0:
            table_widget.selectRow(0)
        else:
            current_row = selected_indexes[0].row()
            next_row = current_row + 1
            
            if next_row < table_widget.rowCount():
                table_widget.selectRow(next_row)

    
    def moveChildSelectionUp(self):
        table_widget = self.tab_widget2.currentWidget()
        selected_indexes = table_widget.selectedIndexes()
        
        if len(selected_indexes) == 0:
            table_widget.selectRow(0)
        else:
            current_row = selected_indexes[0].row()
            prev_row = current_row - 1
            

            table_widget.selectRow(prev_row)


    def moveChildSelectionBottom(self):
        table_widget = self.tab_widget2.currentWidget()
        
        
        last_row = table_widget.rowCount() - 1
            
        if last_row == table_widget.rowCount() - 1:
            table_widget.selectRow(last_row)

    
    def moveChildSelectionTop(self):
        table_widget = self.tab_widget2.currentWidget()
        
        table_widget.selectRow(0)


    def getColumnFromSelectedItem(self, table_widget):
        selected_items = table_widget.selectedItems()
        if len(selected_items) > 0:
            selected_item = selected_items[0]
            column_index = selected_item.column()
            column_header_item = table_widget.horizontalHeaderItem(column_index)
            if column_header_item is not None:
                column_name = column_header_item.text()
                return column_name
        return None



        
