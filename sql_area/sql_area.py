from PySide2 import QtWidgets

class SqlArea(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        
        # Create a vertical layout for this widget
        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(0,0,0,0)
        layout.setSpacing(0)
        # Create the first tab widget
        tab_widget1 = QtWidgets.QTabWidget()

        # Create and add tabs to the first tab widget
        tab1_1 = QtWidgets.QLabel("Tab 1")
        tab1_2 = QtWidgets.QLabel("Tab 2")
        tab_widget1.addTab(tab1_1, "Tab 1")
        tab_widget1.addTab(tab1_2, "Tab 2")

        # Create the second tab widget
        tab_widget2 = QtWidgets.QTabWidget()

        # Create and add tabs to the second tab widget
        tab2_1 = QtWidgets.QLabel("Tab 1")
        tab2_2 = QtWidgets.QLabel("Tab 2")
        tab_widget2.addTab(tab2_1, "Tab 1")
        tab_widget2.addTab(tab2_2, "Tab 2")

        # Add the tab widgets to the layout
        layout.addWidget(tab_widget1)
        layout.addWidget(tab_widget2)