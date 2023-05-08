from PySide2 import QtWidgets, QtCore
from plugin_framework.extension import Extension
from plugins.arango_workspace.widgets.dock_widget import DockWidget


class Plugin(Extension):
    def __init__(self, specification, iface):
        """
        :param iface: main_window aplikacije
        """
        super().__init__(specification, iface)
        # TODO: ukoliko u nekom plugin-u treba sacuvati referencu na iface, napraviti atribut
        self.open_action = QtWidgets.QAction("&About")
        self.open_action.triggered.connect(self.open_help)
        print("Help plugin initialized!")

    # FIXME: implementacija apstraktnih metoda
    def activate(self):
        self.kontejner = QtWidgets.QWidget()
        self._layout = QtWidgets.QVBoxLayout()

        self.tabWidget = QtWidgets.QTabWidget()
        self.tabWidget.setTabsClosable(True)
        self.tabWidget.tabCloseRequested.connect(self.delete_tab)

        self.dock_widget = DockWidget("NoSQL Workspace", self.iface)
        self.iface.addDockWidget(QtCore.Qt.LeftDockWidgetArea, self.dock_widget)
        self.dock_widget.setWidget(self.kontejner)
        self.kontejner.setLayout(self._layout)
        self._layout.addWidget(self.tabWidget)

        self.height = self.iface.height() / 2 

        self.dock_widget.setFixedSize(200, int(self.height))

        self.label1 = QtWidgets.QLabel()
        self.label1.setText("To be implemented...")

        self.label2 = QtWidgets.QLabel()
        self.label2.setText("To be implemented...")


        self.tabWidget.addTab(self.label1, "ArangoDB")
        self.tabWidget.addTab(self.label2, "MongoDB")


        self.activated = True

    def deactivate(self):
        self.iface.removeDockWidget(self.dock_widget)
        if self.iface.layout.itemAt(0) is not None:
            self.iface.layout.itemAt(0).widget().setParent(None)            
            self.iface.layout.itemAt(0).widget().setParent(None)
        self.activated = False
        print("Deactivated")

    def open_help(self):
        self.widget.show()
    
    def delete_tab(self, index):      
        self.tabWidget.removeTab(index)