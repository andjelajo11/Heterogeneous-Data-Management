import sys, json
from PySide2 import QtWidgets
from plugin_framework.plugin_registry import PluginRegistry
from ui.main_window import MainWindow

from ui.splashScreenUi import Ui_Splash
from splashCla import SplashScreen

def _load_configuration(path="configuration.json"):
    with open(path, "r", encoding="utf-8") as fp:
        config = json.load(fp)
        return config

if __name__ == "__main__":
    config = _load_configuration()


    application = QtWidgets.QApplication(sys.argv)

    main_window = MainWindow(config)
    window = SplashScreen()
    plugin_registry = PluginRegistry("plugins", main_window)

    main_window.add_plugin_registry(plugin_registry)

    main_window.show()
    window.show()
    sys.exit(application.exec_())