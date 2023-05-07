from PySide2 import QtWidgets, QtCore
from plugin_framework.extension import Extension
from plugins.MySql_workspace.widgets.dock_widget import DockWidget


class Plugin(Extension):
    def __init__(self, specification, iface):
        """
        :param iface: main_window aplikacije
        """
        super().__init__(specification, iface)
    # FIXME: implementacija apstraktnih metoda
    def activate(self):
        self.tabWidgetMain = QtWidgets.QTabWidget()
        self.tabWidgetConnected = QtWidgets.QTabWidget()
        self.label1 = QtWidgets.QLabel()
        self.label2 = QtWidgets.QLabel()
        self.label1.setText("Main Table: To be implemented...")
        self.label2.setText("Connected Table: To be implemented...")
        self.container = QtWidgets.QWidget()
        self.layout = QtWidgets.QVBoxLayout()
        self.container.setLayout(self.layout)
        self.layout.addWidget(self.tabWidgetMain)
        self.layout.addWidget(self.tabWidgetConnected)
        self.iface.layout.addWidget(self.container)
        self.tabWidgetMain.addTab(self.label1, "primer")
        self.tabWidgetConnected.addTab(self.label2, "primer")

        self.activated = True

    def deactivate(self):
        self.activated = False
        self.iface.layout.itemAt(0).widget().setParent(None)
        self.iface.layout.itemAt(0).widget().setParent(None)
        print("Deactivated")

    def open_help(self):
        self.widget.show()
    
    def delete_tab(self, index):      
        self.tabWidget.removeTab(index)