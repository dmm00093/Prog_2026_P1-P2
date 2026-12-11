from PyQt6.QtWidgets import QMainWindow
from vista.ui_ventana_principal import Ui_VentanaPrincipal

class VentanaPrincipal(QMainWindow, Ui_VentanaPrincipal):

    def __init__(self):
        super().__init__()
        self.setupUi(self)