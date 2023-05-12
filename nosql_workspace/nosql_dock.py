from PySide2 import QtWidgets, QtCore


class NoSqlDockWidget(QtWidgets.QDockWidget):

    clicked = QtCore.Signal(str, str)
    def __init__(self, title):
        super().__init__(title)
        self.setFeatures(QtWidgets.QDockWidget.NoDockWidgetFeatures)

        text = QtWidgets.QPlainTextEdit()
        self.setWidget(text)