from PyQt6.QtWidgets import QMainWindow, QMessageBox, QInputDialog
from vista.ui_ventana_principal import Ui_VentanaPrincipal

class VentanaPrincipal(QMainWindow, Ui_VentanaPrincipal):

    def __init__(self):
        super().__init__()
        self.setupUi(self)

    # Metodos generales #

    def activar_guardar(self):
        self.pushButton_Guardar.setEnabled(True)

    def mostrar_error(self, error): # popup error
        QMessageBox.critical(self, "Error", error)

    def mostrar_mensaje(self, mensaje):
        QMessageBox.information(self, "Mensaje", mensaje)

    # Metodos de vista PARA las dos cajas de texto superiores #

    def get_nombre_fichero(self):
        return self.lineEdit_TextoNomFich.text() # cuadro texto cargar fichero

    def mostrar_info_habs(self, texto):
        self.textEdit_TextoInfHabs.setPlainText(texto) # cQluadro grande texto derecho

    def mostrar_lista_habitaciones(self, nombres): # cuadro pequeño texto izquierda
        self.listHabitaciones.clear() # limpiamos lista
        self.listHabitaciones.addItems(nombres)

    # Metodos de vista PARA la caja de dispositivos y los botones asociados #

    def mostrar_lista_dispositivos(self, dispositivos):
        self.listDispositivos.clear()
        self.listDispositivos.addItems(dispositivos)

    def get_dispositivo_seleccionado(self):
        disp = self.listDispositivos.currentItem()
        if disp is None:
            return ""
        return disp.text()

    def get_habitacion_seleccionada(self):
        hab = self.listHabitaciones.currentItem()
        if hab is None:
            return ""
        return hab.text()

    def pedir_habitacion_destino(self, habitaciones):
        destino, ok = (QInputDialog.getItem
                       (self, "Mover dispositivo", "Habitación de destino:",
                        habitaciones, 0, False))
        # self : ventana que aparece
        # mover disp : titulo
        # hab destino: texto desplegable
        # habitaciones: str con las habs
        # 0: primera opcion al abrir
        # false: solo podemos escoger no escribir
        # destino : texto elegido
        # ok: True si pulsas Aceptar, False si pulsas Cancelar o cierras

        if ok == False:
            return ""
        else:
            return destino




