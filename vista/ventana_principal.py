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

    def activar_botones_dispositivos(self, estado):
        self.pushButton_Encender.setEnabled(estado)
        self.pushButton_Apagar.setEnabled(estado)
        self.pushButton_CambiarIntensidad.setEnabled(estado)
        self.pushButton_MoverA.setEnabled(estado)
        self.pushButton_Quitar.setEnabled(estado)

    def activar_botones_habitaciones(self, estado):
        self.pushButton_quitarHabi.setEnabled(estado)
        self.pushButton_AniadirDisp.setEnabled(estado)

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
        self.listDispositivos.addItems(dispositivos) # widget

    def get_dispositivo_seleccionado(self):
        disp = self.listDispositivos.currentItem() # widget
        if disp is None:
            return ""
        return disp.text()

    def cambiar_intensidad(self, int_actual, int_max, int_min):
        int_nueva, ok = QInputDialog.getInt(self,
                                            f"Cambio de intensidad (max={int_max}, min={int_min}",
                                            "Nueva intensidad:",
                                            int_actual, int_min, int_max, 1)
        # int_actual : valor actual
        # int_min : --
        # int_max : --
        # 1 : cantidad que sube o baja la flechita

        if ok == False:
            return int_actual # ponemos al valor actual
        else:
            return int_nueva

    def pedir_tipo_dispositivo(self):
        # getItem simple para obtener el tipo
        dispositivo, ok = QInputDialog.getItem(self, "Añadir dispositivo",
                                           "Tipo:", ["Bombilla", "Aire acondicionado"],
                                           0, False)
        if ok == False:
            return ""
        else:
            return dispositivo

    def pedir_texto_dispositivo(self, titulo, etiqueta):
        '''     user escribe texto
                titulo: título de la ventanita. etiqueta: lo que se pregunta (p. ej. "Nombre:").
                Devuelve el texto escrito (sin espacios en los extremos), o "" si cancela.
        '''
        texto, ok = QInputDialog.getText(self, titulo, etiqueta)
        if ok == False:
            return ""
        return texto.strip() # limpiamos el texto

    def get_habitacion_seleccionada(self):
        hab = self.listHabitaciones.currentItem() # toca el widget. no lo coge del modelo. para aclararme.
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

    def pedir_nombre_habitacion(self):
        # Pedimos nombre habitacion con QInputDialog.getText
        habitacion, ok = QInputDialog.getText(self, "Añadir habitación", "Nombre de la habitación:")
        habitacion = habitacion.strip() # quitamos espacios y esas cosas

        if ok == False:
            return ""
        else:
            return habitacion

    def pedir_confirmacion(self, nombre_hab):
        # Pedimos si el usuario quiere seguir o no con qMessageBox.question
        respuesta = QMessageBox.question(self, "Eliminar habitación",
                                         f"¿Eliminar {nombre_hab} y todos sus dispositivos?")

        if respuesta == QMessageBox.StandardButton.Yes:
            return True
        else:
            return False




