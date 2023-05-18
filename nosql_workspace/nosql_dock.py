from PySide2.QtGui import QStandardItemModel, QStandardItem
from PySide2 import QtWidgets, QtCore
import json
from pymongo import MongoClient
import pymongo.errors


class NoSqlDockWidget(QtWidgets.QDockWidget):
    clicked = QtCore.Signal(str, str)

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
        self.mongoLayout.addWidget(self.loadMongoDbButton)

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
                item = QStandardItem(database)
                self.mongoTreeModel.appendRow(item)
        except pymongo.errors.ConnectionFailure:
            print("Greška prilikom povezivanja na MongoDB server")

        # Implementirajte ostatak logike za učitavanje baza i ažuriranje modela

        # Emitovanje signala da je baza izabrana
        selected_database = "selected_database"
        self.clicked.emit("mongodb", selected_database)