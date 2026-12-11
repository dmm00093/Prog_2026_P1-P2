import sys
from PyQt6.QtWidgets import QApplication
from vista.ventana_principal import VentanaPrincipal
from libs.hogarDisps import Hogar
from controlador.controlador_principal import ControladorPrincipal

app = QApplication(sys.argv)
modelo = Hogar()
vista = VentanaPrincipal()
controlador = ControladorPrincipal(modelo, vista)
vista.show()
sys.exit(app.exec())