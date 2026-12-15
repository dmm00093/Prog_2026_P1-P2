import sys
from PyQt6.QtWidgets import QApplication
from vista.ventana_principal import VentanaPrincipal
from libs.hogarDisps import Hogar
from controlador.controlador_principal import ControladorPrincipal

# Inicio app
app = QApplication(sys.argv)
# MVC - Modelo, Vista, Controlador
modelo = Hogar() # Librerias = modelo
vista = VentanaPrincipal() # Vista
controlador = ControladorPrincipal(modelo, vista) # Controlador maneja ambos
# Lanzamos app
vista.show()
# Salimos
sys.exit(app.exec())