import sys
import json
from PySide2 import QtWidgets
from plugin_framework.plugin_registry import PluginRegistry
from ui.main_window import MainWindow


from PyQt5.QtWidgets import QApplication, QMessageBox

def _load_configuration(path="configuration.json"):
    with open(path, "r", encoding="utf-8") as fp:
        config = json.load(fp)
        return config

def pokreni_aplikaciju(config):
    application = QtWidgets.QApplication(sys.argv)

    main_window = MainWindow(config)
    plugin_registry = PluginRegistry("plugins", main_window)

    main_window.add_plugin_registry(plugin_registry)

    main_window.show()
    sys.exit(application.exec_())

def prikazi_message_box(config):
    app = QApplication([])
    msg_box = QMessageBox()
    msg_box.setWindowTitle("Polyinfo")
    msg_box.setMinimumSize(400, 200)
    msg_box.setText("""Pokrenuli ste Poliglotski rukovalac informacionim resursima.
     Da li želite da nastavite?""")
    msg_box.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
    
    # Obrada klika na dugmad
    button_clicked = msg_box.exec_()
    if button_clicked == QMessageBox.Yes:
        pokreni_aplikaciju(config)
    else:
        msg_box.reject()

    app.quit()
    

if __name__ == "__main__":
    config = _load_configuration()
    prikazi_message_box(config)