from PySide2 import QtWidgets, QtGui, QtCore
from PySide2.QtWidgets import  QSplitter
from PySide2.QtCore import Qt

from .plugin_manager import PluginManager
from sql_workspace.sql_dock import SqlDockWidget
from nosql_workspace.nosql_dock import NoSqlDockWidget
from sql_area.sql_area import SqlArea
from nosql_area.nosql_area import NoSqlArea


class MainWindow(QtWidgets.QMainWindow):
    layout = QtWidgets.QVBoxLayout()
    layout_horizontal = QtWidgets.QHBoxLayout()
    def __init__(self, config, parent=None):
        super().__init__(parent)
        self.config = config
        self.setWindowTitle(self.config["title"])
        self.setWindowIcon(QtGui.QIcon(self.config["icon"]))
        self.resize(self.config["window_size"]["width"], self.config["window_size"]["height"])
        layout = QtWidgets.QVBoxLayout()
        self.setLayout(layout)
        # registar plugin-ova
        self.plugin_registry = None
        #meni
        self.menu_bar = QtWidgets.QMenuBar(self)
        #toolbar
        self.tool_bar = QtWidgets.QToolBar("Toolbar",self)
        #statusbar
        self.status_bar = QtWidgets.QStatusBar(self)
        #centralwidget
        self.central_widget = QtWidgets.QWidget(self)
        self.central_widget.setLayout(self.layout)

        self.splitter = QSplitter(Qt.Vertical)
        
        
        self.actions_dict = {
            # FIXME: ispraviti ikonicu na X
            "quit": QtWidgets.QAction(QtGui.QIcon("resources/icons/prohibition-button.png"), "&Quit", self),
            "plugin_manager": QtWidgets.QAction(QtGui.QIcon("resources/icons/puzzleplus.png"), "&Plugin Manager", self)
            # TODO: dodati i ostale akcije za help i za npr. osnovno za dokument
            # dodati open...
        }

        self._bind_actions()
        self.add_sql()
        self.add_nosql()
        self._populate_menu_bar()

        self.setMenuBar(self.menu_bar)
        self.addToolBar(self.tool_bar)
        self.setStatusBar(self.status_bar)
        self.setCentralWidget(self.central_widget)
        # self.setLayout(self.layout)



    def _populate_menu_bar(self):
        file_menu = QtWidgets.QMenu("&File", self.menu_bar)
        plugins_menu = QtWidgets.QMenu("&Plugins", self.menu_bar)
        help_menu = QtWidgets.QMenu("&Help", self.menu_bar)

        file_menu.addAction(self.actions_dict["quit"])
        plugins_menu.addAction(self.actions_dict["plugin_manager"])

        self.menu_bar.addMenu(file_menu)
        self.menu_bar.addMenu(plugins_menu)
        self.menu_bar.addMenu(help_menu)

    def _bind_actions(self):
        self.actions_dict["quit"].setShortcut("Ctrl+Q")
        self.actions_dict["quit"].triggered.connect(self.close)
        self.actions_dict["plugin_manager"].triggered.connect(self.open_plugin_manager)

    def add_plugin_registry(self, registry):
        self.plugin_registry = registry

    # ********************************** #
    # Metode koje sluze za obradu akcija #
    # ********************************** #
    def open_plugin_manager(self):
        manager = PluginManager(self, self.plugin_registry)
        manager.show()

    # *************************************** #
    # Metode koje ce koristiti drugi widget-i #
    # *************************************** #
    # TODO: proveriti koje metode bi jos bile od znacaja
    def set_status_message(self, message=""):
        self.status_bar.clearMessage()
        self.status_bar.showMessage(message)

    def add_menu_action(self, menu_name, action):
        menues = self.menu_bar.findChildren(QtWidgets.QMenu)
        for menu in menues:
            if menu.title() == menu_name:
                menu.addAction(action)
                break
    
    def remove_menu_action(self, menu_name, action):
        menues = self.menu_bar.findChildren(QtWidgets.QMenu)
        for menu in menues:
            if menu.title() == menu_name:
                menu.removeAction(action)
                break

    def add_menu(self, menu):
        self.menu_bar.addMenu(menu)

    
    def add_sql(self):
        # self.sql_dock = SqlDockWidget("SQL Workspace")
        # self.sql_area = SqlArea()
        # self.addDockWidget(QtCore.Qt.LeftDockWidgetArea, self.sql_dock)
        # self.layout.addWidget(self.sql_area)
        self.sql_dock = SqlDockWidget("SQL Workspace")
        self.sql_dock.setMinimumSize(200, 200)
        self.sql_dock.setMaximumSize(200, 370)
        self.sql_area = SqlArea()
        # self.splitter.addWidget(self.sql_dock)
        # self.splitter.addWidget(self.sql_area)
        # self.splitter.setSizes([self.height() // 2, self.height() // 2])


        sql_widget = QtWidgets.QWidget()
        sql_layout =QtWidgets.QVBoxLayout(sql_widget)
        sql_layout.addWidget(self.sql_area)
        sql_layout.addWidget(self.sql_dock)


        self.addDockWidget(QtCore.Qt.LeftDockWidgetArea, self.sql_dock)
        self.layout.addWidget(sql_widget)
        self.setCentralWidget(self.splitter)
        

    def add_nosql(self):
        # self.no_sql_dock = NoSqlDockWidget("NOSQL Workspace")
        self.nosql_area = NoSqlArea()
        # self.nosql_area.setMinimumSize(700, 300)
        # self.nosql_area.setMaximumSize(700, 300)
        # self.addDockWidget(QtCore.Qt.LeftDockWidgetArea, self.no_sql_dock)
        self.layout.addWidget(self.nosql_area)
        self.layout.setAlignment(Qt.AlignLeft)
        # self.layout.setAlignment(QtCore.Qt.AlignLeft)

    

    