from libs.ficheros_lib import fichManager
from libs.hogarDisps import Hogar

class ControladorPrincipal:

    def __init__(self, modelo, vista):
        self.__modelo = modelo # librerias
        self.__vista = vista # vista

        # botones #
        self.__vista.pushButton_Salir.clicked.connect(self.salir) # boton salir
        self.__vista.pushButton_CargarFich.clicked.connect(self.cargar_fichero) # boton cargar fichero
        # lista
        self.__vista.listHabitaciones.currentTextChanged.connect(self.mostrar_habitacion) # cualquier boton de la lista
        # guardar
        self.__vista.pushButton_Guardar.clicked.connect(self.guardar_fichero)
        # encender y apagar
        self.__vista.pushButton_Encender.clicked.connect(self.encender_dispositivo)
        self.__vista.pushButton_Apagar.clicked.connect(self.apagar_dispositivo)
        # quitar dispositivo
        self.__vista.pushButton_Quitar.clicked.connect(self.quitar_dispositivo)
        # mover dispositivo
        self.__vista.pushButton_MoverA.clicked.connect(self.mover_dispositivo)

    # Funciones para operar con los dispositivos #

    def encender_dispositivo(self):
        nombre_hab = self.__vista.get_habitacion_seleccionada() # obtenemos hab
        nombre_disp = self.__vista.get_dispositivo_seleccionado() # -- disp
        if nombre_disp == "":
            self.__vista.mostrar_error("Error: debes seleccionar un dispositivo")
            return
        try:
            disp = self.__modelo.get_dispositivo(nombre_hab, nombre_disp) # objeto
            self.__modelo.encender_dispositivo(nombre_hab, disp) # encendemos objeto en hab
            # antes hice disp.encender. esto viola el mvc, asi que no, usemos mejor las funciones
            # disponibles del hogar. cuidado.
            # Refrescamos y mostramos texto
            texto = self.__modelo.mostrar_texto_habitacion_unica_sinANSI(nombre_hab)  # obtenemos info hab
            self.__vista.mostrar_info_habs(texto)  # display hab en cuadro texto
        except Exception as error:
            self.__vista.mostrar_error(str(error))

    def apagar_dispositivo(self):
        nombre_hab = self.__vista.get_habitacion_seleccionada()
        nombre_disp = self.__vista.get_dispositivo_seleccionado()
        if nombre_disp == "":
            self.__vista.mostrar_error("Error: debes seleccionar un dispositivo")
            return
        try:
            disp = self.__modelo.get_dispositivo(nombre_hab, nombre_disp)
            self.__modelo.apagar_dispositivo(nombre_hab, disp)
            # Refrescamos y mostramos texto
            texto = self.__modelo.mostrar_texto_habitacion_unica_sinANSI(nombre_hab)  # obtenemos info hab
            self.__vista.mostrar_info_habs(texto)  # display hab en cuadro texto
        except Exception as error:
            self.__vista.mostrar_error(str(error))

    def quitar_dispositivo(self):
        nombre_hab = self.__vista.get_habitacion_seleccionada()
        nombre_disp = self.__vista.get_dispositivo_seleccionado()
        if nombre_disp == "":
            self.__vista.mostrar_error("Error: debes seleccionar un dispositivo")
            return
        try:
            disp = self.__modelo.get_dispositivo(nombre_hab, nombre_disp)
            self.__modelo.quitar_dispositivo(nombre_hab, disp) # borramos
            # Refrescamos texto
            dispositivos = self.__modelo.get_nombres_dispositivos(nombre_hab)
            self.__vista.mostrar_lista_dispositivos(dispositivos)
            # Mostramos texto
            texto = self.__modelo.mostrar_texto_habitacion_unica_sinANSI(nombre_hab)  # obtenemos info hab
            self.__vista.mostrar_info_habs(texto)  # display hab en cuadro texto
        except Exception as error:
            self.__vista.mostrar_error(str(error))

    def mover_dispositivo(self):
        nombre_hab = self.__vista.get_habitacion_seleccionada() # obtenemos hab
        nombre_disp = self.__vista.get_dispositivo_seleccionado() # obtenemos disp
        habitaciones = self.__modelo.get_nombres_habitaciones() # obtenemos lista de habs
        if nombre_disp == "":
            self.__vista.mostrar_error("Error: debes seleccionar un dispositivo")
            return
        habitaciones.remove(nombre_hab) # quitamos el origen como opcion
        destino = self.__vista.pedir_habitacion_destino(habitaciones)
        if destino == "":
            return # salimos si no hay destino
        try:
            disp = self.__modelo.get_dispositivo(nombre_hab, nombre_disp)
            self.__modelo.mover_dispositivo(nombre_hab, destino, disp)
            # Refrescamos texto
            dispositivos = self.__modelo.get_nombres_dispositivos(nombre_hab)
            self.__vista.mostrar_lista_dispositivos(dispositivos)
            # Mostramos texto
            texto = self.__modelo.mostrar_texto_habitacion_unica_sinANSI(nombre_hab)  # obtenemos info hab
            self.__vista.mostrar_info_habs(texto)  # display hab en cuadro texto
        except Exception as error:
            self.__vista.mostrar_error(str(error))

    # Funciones interfaz #

    def salir(self): # salir
        self.__vista.close()

    def cargar_fichero(self):
        nomFich = self.__vista.get_nombre_fichero() # obtencion nombre fichero escrito por usuario
        try:
            self.__modelo = fichManager.cargar_datos_v2(nomFich) # cargamos
            self.__vista.activar_guardar() # activamos guardar

            habitaciones = self.__modelo.get_nombres_habitaciones() # lista nombres
            self.__vista.mostrar_lista_habitaciones(habitaciones) # mostramos lista

            #texto = self.__modelo.mostrar_hogar_texto_sinANSI()
            #self.__vista.mostrar_info_habs(texto) # mostramos texto
        except Exception as error:
            self.__vista.mostrar_error(str(error)) # error (ventana error de windows)

    def guardar_fichero(self):
        nomFich = self.__vista.get_nombre_fichero() # nombre fichero
        try:
            fichManager.guardar_datos_v2(nomFich, self.__modelo) # guardamos
            self.__vista.mostrar_mensaje("Guardado exitoso") # popup OK
        except Exception as error:
            self.__vista.mostrar_error(str(error)) # error

    def mostrar_habitacion(self, nombre_hab):
        if nombre_hab == "": # volvemos al clear
            self.__vista.mostrar_info_habs("") # lo dejamos vacio
            self.__vista.mostrar_lista_dispositivos([]) # lo dejamos vacio
            return
        try:
            # ventana superior #
            texto = self.__modelo.mostrar_texto_habitacion_unica_sinANSI(nombre_hab) # obtenemos info hab
            self.__vista.mostrar_info_habs(texto) # display hab en cuadro texto
            # ventana inferior #
            dispositivos = self.__modelo.get_nombres_dispositivos(nombre_hab) # obtenemos disps
            self.__vista.mostrar_lista_dispositivos(dispositivos) # display disps en cuadro texto
        except Exception as error:
            self.__vista.mostrar_error(str(error))



