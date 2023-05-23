from PySide2 import QtWidgets
from pymongo import MongoClient
from PySide2.QtCore import Qt
from PySide2.QtWidgets import QTableWidget, QTableWidgetItem


class NoSqlArea(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()


        layout = QtWidgets.QVBoxLayout()        
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        self.setLayout(layout)
        self.tabWidget = QtWidgets.QTabWidget()
        self.tabWidget.setTabsClosable(True)
        self.tabWidget.tabCloseRequested.connect(self.closeTab)

        layout.addWidget(self.tabWidget)
        

    
    def onClicked(self, col, database):
        client = MongoClient('mongodb://localhost:27017/')
        db = client[database]
        collection = db[col]

        table = QTableWidget()
        cursor = collection.find()
        data = list(cursor)

        table.setRowCount(len(data))
        table.setColumnCount(len(data[0]))

        for row, item in enumerate(data):
            for column, value in enumerate(item.values()):
                table.setItem(row, column, QTableWidgetItem(str(value)))

        

        table.setHorizontalHeaderLabels(item.keys())
        table.horizontalHeader().setStretchLastSection(True)
        table.verticalHeader().setVisible(False)
        table.setEditTriggers(QTableWidget.NoEditTriggers)
        table.setSelectionMode(QTableWidget.NoSelection)
        table.setFocusPolicy(Qt.NoFocus)

        self.tabWidget.addTab(table, "" + str(col))

    def closeTab(self, index):
        self.tabWidget.removeTab(index)





