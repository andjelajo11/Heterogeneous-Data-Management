from PySide2 import QtWidgets
from PySide2 import QtCore
from PySide2.QtWidgets import QPushButton
from PySide2.QtWidgets import QMainWindow
from ui.splashScreenUi import Ui_Splash



class SplashScreen(QMainWindow):
    def __init__(self):
        QMainWindow.__init__(self)
        self.ui = Ui_Splash()
        self.ui.setupUi(self)
        #REMOVE TITLE BAR
        # self.setWindowFlag(QtCore.Qt.FramelessWindowHint)
        # self.setAttribute(QtCore.Qt.WA_TranslucentBackground)
        
        