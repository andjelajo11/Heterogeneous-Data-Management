from PySide2.QtGui import QStandardItemModel, QStandardItem
from PySide2.QtGui import QStandardItemModel, QStandardItem
from PySide2 import QtWidgets, QtCore
import json
from pymongo import MongoClient
import pymongo.errors


class NoSqlDockWidget(QtWidgets.QDockWidget):
    clicked = QtCore.Signal(str, str)

    def __init__(self, title, nosql_area):

    def __init__(self, title, nosql_area):
        super().__init__(title)
        self.setFeatures(QtWidgets.QDockWidget.NoDockWidgetFeatures)

        self.nosql_area = nosql_area

        self.mongoTreeModel = QStandardItemModel()

        self.tabWidget = QtWidgets.QTabWidget()

        # MongoDB tab
        self.mongoTab = QtWidgets.QWidget()
        self.mongoLayout = QtWidgets.QVBoxLayout(self.mongoTab)
        self.mongoLayout.setContentsMargins(0, 0, 0, 0)

        self.loadMongoDbButton = QtWidgets.QPushButton("Učitaj bazu")
                # # sytle
        self.loadMongoDbButton.setStyle(QtWidgets.QStyleFactory.create("Fusion"))  # Use Fusion style
        self.loadMongoDbButton.setProperty("class", "QPushButton")
        self.loadMongoDbButton.setProperty("borders", "True")
        self.loadMongoDbButton.setProperty("borderRadius", "10px")

        self.mongoLayout.addWidget(self.loadMongoDbButton)

        self.deleteDatabaseButton = QtWidgets.QPushButton("Obrisi bazu")
        self.deleteDatabaseButton.setStyle(QtWidgets.QStyleFactory.create("Fusion"))  # Use Fusion style
        self.deleteDatabaseButton.setProperty("class", "QPushButton")
        self.deleteDatabaseButton.setProperty("borders", "True")
        self.deleteDatabaseButton.setProperty("borderRadius", "10px")

        self.mongoLayout.addWidget(self.deleteDatabaseButton)


        

        self.mongoTreeView = QtWidgets.QTreeView()
        self.mongoTreeView.setHeaderHidden(True)
        self.mongoTreeView.setModel(self.mongoTreeModel)
        self.mongoLayout.addWidget(self.mongoTreeView)

    

        self.tabWidget.addTab(self.mongoTab, "MongoDB")

        # ArangoDB tab
        self.arangoTab = QtWidgets.QWidget()
        self.tabWidget.addTab(self.arangoTab, "ArangoDB")

        self.setWidget(self.tabWidget)

        self.loadMongoDbButton.clicked.connect(self.loadMongoDatabases)
        self.deleteDatabaseButton.clicked.connect(self.deleteDatabase)

        



    def loadMongoDatabases(self):
        # Učitavanje konfiguracionog fajla
        with open('mongodb_config.json') as config_file:
            config = json.load(config_file)

        # Dobijanje URI iz konfiguracije
        uri = config['host']

        # Povezivanje na MongoDB server
        try:
            client = MongoClient(uri)
            databases = client.list_database_names()
            self.mongoTreeModel.clear()

            for database in databases:
                database_item = QStandardItem(database)
                self.mongoTreeModel.appendRow(database_item)

                # Učitavanje kolekcija za trenutnu bazu podataka
                db = client[database]
                collections = db.list_collection_names()

                for collection in collections:
                    collection_item = QStandardItem(collection)
                    database_item.appendRow(collection_item)

        except pymongo.errors.ConnectionFailure:
            print("Greška prilikom povezivanja na MongoDB server")

        # Emitovanje signala da je baza izabrana
        selected_database = "selected_database"
        self.clicked.emit("mongodb", selected_database)




    def deleteDatabase(self):
        # Povezivanje na MongoDB server
        with open('mongodb_config.json') as config_file:
            config = json.load(config_file)
        uri = config['host']
        client = MongoClient(uri)

        # Izlistavanje svih baza
        databases = client.list_database_names()

        # Prikazivanje dijaloga za odabir baze za brisanje
        database_name, ok = QtWidgets.QInputDialog.getItem(
            self, "Brisanje baze", "Odaberite bazu za brisanje:", databases, 0, False
        )

        if ok and database_name:
            # Potvrda brisanja
            confirm_message = f"Da li ste sigurni da želite da obrišete bazu '{database_name}'?"
            confirm_dialog = QtWidgets.QMessageBox.question(
                self, "Potvrda brisanja", confirm_message,
                QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No
            )

            if confirm_dialog == QtWidgets.QMessageBox.Yes:
                # Brisanje baze
                client.drop_database(database_name)
                print(f"Baza podataka '{database_name}' je uspešno obrisana.")

                # Uklanjanje baze iz TreeView-a
                for i in range(self.mongoTreeModel.rowCount()):
                    item = self.mongoTreeModel.item(i)
                    if item.text() == database_name:
                        self.mongoTreeModel.removeRow(i)
                        break
        else:
            print("Odabir baze za brisanje je obavezan.")




    