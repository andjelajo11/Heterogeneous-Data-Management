from PySide2 import QtWidgets, QtCore


class NoSqlDockWidget(QtWidgets.QDockWidget):

    clicked = QtCore.Signal(str, str)
    def __init__(self, title):
        super().__init__(title)
        # self.setFeatures(QtWidgets.QDockWidget.NoDockWidgetFeatures)

        # text = QtWidgets.QPlainTextEdit()
        # text1 = QtWidgets.QPlainTextEdit()
        # tab = QtWidgets.QTabWidget()
        # tab.addTab(text, "MongoDB")
        # tab.addTab(text1, "ArangoDB")
        # self.setWidget(tab)
        layout = QtWidgets.QVBoxLayout(self)

        # Create the dock widget
        dock_widget = QtWidgets.QDockWidget("Dock Widget", self)

        # Create the inner tab widget
        inner_tab_widget = QtWidgets.QTabWidget()

        # Add some tabs to the inner tab widget
        tab1 = QtWidgets.QWidget()
        tab2 = QtWidgets.QWidget()
        inner_tab_widget.addTab(tab1, "Tab 1")
        inner_tab_widget.addTab(tab2, "Tab 2")

        # Set the inner tab widget as the central widget of the dock widget
        dock_widget.setWidget(inner_tab_widget)

        # Create the main tab widget
        main_tab_widget = QtWidgets.QTabWidget()

        # Add the dock widget as a tab in the main tab widget
        main_tab_widget.addTab(dock_widget, "Dock Tab")

        # Add the main tab widget to the layout of the NoSqlArea widget
        layout.addWidget(main_tab_widget)