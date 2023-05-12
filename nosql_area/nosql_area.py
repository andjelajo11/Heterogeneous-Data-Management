from PySide2 import QtWidgets

class NoSqlArea(QtWidgets.QTabWidget):
    def __init__(self):
        super().__init__()

        # Create and add tabs to the first tab widget
        tab1_1 = QtWidgets.QLabel("Tab 1")
        tab1_2 = QtWidgets.QLabel("Tab 2")
        self.addTab(tab1_1, "Tab 1")
        self.addTab(tab1_2, "Tab 2")
