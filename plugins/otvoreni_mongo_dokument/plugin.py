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


        self.activated = True

    def deactivate(self):
        self.activated = False
        print("Deactivated")

    def open_help(self):
        self.widget.show()
    
    def delete_tab(self, index):      
        self.tabWidget.removeTab(index)