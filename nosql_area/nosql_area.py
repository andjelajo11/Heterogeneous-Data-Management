
from PySide2 import QtWidgets

class NoSqlArea(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        # Create a QTabWidget
        # Create the outer QTabWidget
        self.layout_box=QtWidgets.QVBoxLayout()
        # self.dock= QtWidgets.QDockWidget()
        self.tab_widget = QtWidgets.QTabWidget()

        # Create the first outer tab
        outer_tab1 = QtWidgets.QWidget()
        outer_tab_layout1 = QtWidgets.QHBoxLayout(outer_tab1)

        # Create the dock widget for the first outer tab
        dock_widget1 = QtWidgets.QDockWidget("Dock Widget 1", outer_tab1)
        dock_widget1.setWidget(QtWidgets.QLabel("Dock Widget Contents 1"))
        dock_widget1.setFeatures(QtWidgets.QDockWidget.DockWidgetFloatable)
        dock_widget1.setMinimumSize(200, 300)
        dock_widget1.setMaximumSize(200, 200)

        # Add the dock widget to the layout of the first outer tab
        outer_tab_layout1.addWidget(dock_widget1)

        # Create the inner tab widget for the first outer tab
        inner_tab_widget1 = QtWidgets.QTabWidget(outer_tab1)
        inner_tab_widget1.addTab(QtWidgets.QWidget(), "Dok 1")

        # Add the inner tab widget to the layout of the first outer tab
        outer_tab_layout1.addWidget(inner_tab_widget1)
        
        # self.layout_box.addWidget(self.dock)
        
        self.layout_box.addWidget(self.tab_widget)

        # Add the first outer tab to the outer tab widget
        self.tab_widget.addTab(outer_tab1, "MongoDB")

        # Create the second outer tab
        outer_tab2 = QtWidgets.QWidget()
        outer_tab_layout2 = QtWidgets.QHBoxLayout(outer_tab2)

        # Create the dock widget for the second outer tab
        dock_widget2 = QtWidgets.QDockWidget("Dock Widget 2", outer_tab2)
        dock_widget2.setWidget(QtWidgets.QLabel("Dock Widget Contents 2"))
        dock_widget2.setFeatures(QtWidgets.QDockWidget.DockWidgetFloatable)
        dock_widget2.setMinimumSize(200, 300)
        dock_widget2.setMaximumSize(200, 200)

        # Add the dock widget to the layout of the second outer tab
        outer_tab_layout2.addWidget(dock_widget2)

        # Create the inner tab widget for the second outer tab
        inner_tab_widget2 = QtWidgets.QTabWidget(outer_tab2)
        inner_tab_widget2.addTab(QtWidgets.QWidget(), "Graf 2")

        # Add the inner tab widget to the layout of the second outer tab
        outer_tab_layout2.addWidget(inner_tab_widget2)

        # Add the second outer tab to the outer tab widget
        self.tab_widget.addTab(outer_tab2, "ArangoDB")

        # Create a layout for the main widget
        main_layout = QtWidgets.QVBoxLayout(self)
        main_layout.addWidget(self.tab_widget)