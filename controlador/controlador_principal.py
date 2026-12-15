from libs.ficheros_lib import fichManager

class ControladorPrincipal:

    def __init__(self, modelo, vista):
        self.__modelo = modelo
        self.__vista = vista

        # salir de la ventana
        self.__vista.pushButton_Salir.clicked.connect(self.salir)
        self.__vista.pushButton_CargarFich.clicked.connect(self.cargar_fichero)
        # lista
        self.__vista.listHabitaciones.currentTextChanged.connect(self.mostrar_habitacion)

    def salir(self):
        self.__vista.close()

    def cargar_fichero(self):
        nomFich = self.__vista.get_nombre_fichero() # obtencion nombre fichero escrito por usuario
        try:
            self.__modelo = fichManager.cargar_datos_v2(nomFich) # cargamos

            habitaciones = self.__modelo.get_nombres_habitaciones() # lista nombres
            self.__vista.mostrar_lista_habitaciones(habitaciones) # mostramos lista

            #texto = self.__modelo.mostrar_hogar_texto_sinANSI()
            #self.__vista.mostrar_info_habs(texto) # mostramos texto
        except Exception as error:
            self.__vista.mostrar_error(str(error)) # error (ventana error de windows)

    def mostrar_habitacion(self, nombre_hab):
        if nombre_hab == "": # volvemos al clear
            return
        texto = self.__modelo.mostrar_texto_habitacion_unica_sinANSI(nombre_hab) # obtenemos info hab
        self.__vista.mostrar_info_habs(texto) # display hab
