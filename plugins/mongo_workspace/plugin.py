from PySide2 import QtWidgets, QtCore
from plugin_framework.extension import Extension
from plugins.MySql_workspace.widgets.dock_widget import DockWidget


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
        self.activated = True

    def deactivate(self):
        self.activated = False
        print("Deactivated")

    def open_help(self):
        self.widget.show()
    
    def delete_tab(self, index):      
        self.tabWidget.removeTab(index)