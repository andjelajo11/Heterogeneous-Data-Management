import sys
from PySide2.QtWidgets import *
from PySide2 import QtWidgets, QtGui, QtCore
from PySide2.QtCore import (QCoreApplication, Qt, QMetaObject)
from PySide2.QtGui import (QFont, QIcon)
from PySide2.QtWidgets import *


class Ui_Splash(object):
    def setupUi(self, MainWindow):
        if MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(500, 480)
        MainWindow.setGeometry(750, 480, 0, 0)
        
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.centralwidget.setStyleSheet("background-color:white;")
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        font = QFont()
        font.setFamily(u"Roboto Thin")
        font.setPointSize(8)
        self.label.setFont(font)
        self.label.setAlignment(Qt.AlignCenter)


        # dugme1 = QPushButton(MainWindow)
        # dugme1.setText("Yes")
        # dugme1.setObjectName("dugme1")
        # dugme1.setFixedWidth(50)
        # dugme1.move(170,110)
        # dugme1.clicked.connect(self.close())
        

        
        dugme2 = QPushButton(MainWindow)
        dugme2.setText("Da")
        dugme2.setFixedWidth(50)
        dugme2.move(200,110)
        dugme2.clicked.connect(self.onClick2)


        self.verticalLayout.addWidget(self.label)

        self.verticalLayout.addWidget(dugme2, 0, Qt.AlignCenter)
        MainWindow.setCentralWidget(self.centralwidget)
  

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi


    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"PolyInfo", None))
        MainWindow.setWindowIcon(QtGui.QIcon("resources/icons/app-icon2.png"))
        self.label.setText(QCoreApplication.translate("MainWindow", u"""POKRENULI STE POLIGLOTSKI RUKOVALAC INFORMACIONIM RESURSIMA
    Da li zelite da prekinete sesiju?""", None))

        

    def onClick2(self):
        sys.exit()
        
