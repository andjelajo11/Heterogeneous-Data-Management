from PySide2 import QtWidgets, QtCore, QtGui
import mysql.connector
from sql_workspace import config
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


        self.getAllDatabasesButton = QtWidgets.QPushButton("Ucitaj Bazu", self.central_widget)
        self.vertical_layout.addWidget(self.getAllDatabasesButton)

        self.deleteButton = QtWidgets.QPushButton("Obrisi bazu", self.central_widget)
        self.vertical_layout.addWidget(self.deleteButton)

        self.tabWidget = QtWidgets.QTabWidget()
        self.tabWidget.setTabsClosable(True)
        self.tabWidget.tabCloseRequested.connect(self.closeTab)
        self.vertical_layout.addWidget(self.tabWidget)
        self.recnik = {}

        self.getAllDatabasesButton.clicked.connect(self.openDialog)
        self.deleteButton.clicked.connect(self.deleteButtonClicked)

    def openDialog(self):
        dialog = DatabaseSelectionDialog()
        if dialog.exec_() == QtWidgets.QDialog.Accepted:
            self.selected_database = dialog.selectedDatabase()
            self.loadTables()



    def deleteButtonClicked(self):
        dialog = DatabaseSelectionDialog()
        if dialog.exec_() == QtWidgets.QDialog.Accepted:
            selected_database = dialog.selectedDatabase()

            # Provera da li je korisnik siguran da želi da obriše bazu podataka
            reply = QtWidgets.QMessageBox.question(
                self,
                "Brisanje baze podataka",
                f"Da li ste sigurni da želite da obrišete bazu podataka '{selected_database}'?",
                QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No
            )

            if reply == QtWidgets.QMessageBox.Yes:
                myconfig = config.load_config("myconfig.json")

                connection = mysql.connector.connect(
                    host=myconfig["host"],
                    user=myconfig["user"],
                    password=myconfig["password"]
                )
                cursor = connection.cursor()

                query = f"DROP DATABASE {selected_database}"
                cursor.execute(query)
                connection.commit()

                cursor.close()
                connection.close()

                self.tabWidget.clear()

                # Ponovno prikazivanje padajućeg menija sa dostupnim bazama podataka
                # self.openDialog()

                print("Baza podataka uspešno obrisana!")
            else:
                print("Brisanje baze podataka otkazano!")



    

    def loadTables(self):
        

        self.tree_view = QtWidgets.QTreeView()
        self.tree_view.setHeaderHidden(True)
        self.tree_model = QtGui.QStandardItemModel()
        root_item = self.tree_model.invisibleRootItem()
        self.tree_view.setModel(self.tree_model)
        self.tabWidget.addTab(self.tree_view, self.selected_database)
        self.tabWidget.setCurrentWidget(self.tree_view)

        myconfig = config.load_config("myconfig.json")

        connection = mysql.connector.connect(
            host=myconfig["host"],
            user=myconfig["user"],
            password=myconfig["password"],
            db = self.selected_database
        )
        cursor = connection.cursor()
        cursor.execute("SHOW TABLES")


        tables = cursor.fetchall()

        

        for table in tables:
            table_name = table[0]
            item = QtGui.QStandardItem(table_name)
            root_item.appendRow(item)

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

    def closeTab(self, index):
        self.tabWidget.removeTab(index)
