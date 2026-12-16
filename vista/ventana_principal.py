from PyQt6.QtWidgets import QMainWindow, QMessageBox
from vista.ui_ventana_principal import Ui_VentanaPrincipal

class VentanaPrincipal(QMainWindow, Ui_VentanaPrincipal):

    def __init__(self):
        super().__init__()
        self.setupUi(self)

    # Metodos de vista que modifican la ventana #

    def get_nombre_fichero(self):
        return self.lineEdit_TextoNomFich.text() # cuadro texto cargar fichero

    def mostrar_info_habs(self, texto):
        self.textEdit_TextoInfHabs.setPlainText(texto) # cuadro grande texto derecho

    def mostrar_lista_habitaciones(self, nombres): # cuadro pequeño texto izquierda
        self.listHabitaciones.clear() # limpiamos lista
        self.listHabitaciones.addItems(nombres)

    def mostrar_error(self, error): # popup error
        QMessageBox.critical(self, "Error", error)

