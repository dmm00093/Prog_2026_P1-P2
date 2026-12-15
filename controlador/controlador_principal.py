from libs.ficheros_lib import fichManager

class ControladorPrincipal:

    def __init__(self, modelo, vista):
        self.__modelo = modelo
        self.__vista = vista

        # salir de la ventana
        self.__vista.pushButton_Salir.clicked.connect(self.salir)
        self.__vista.pushButton_CargarFich.clicked.connect(self.cargar_fichero)

    def salir(self):
        self.__vista.close()

    def cargar_fichero(self):
        nomFich = self.__vista.get_nombre_fichero() # obtencion nombre fichero escrito por usuario
        try:
            self.__modelo = fichManager.cargar_datos_v2(nomFich)
            texto = self.__modelo.mostrar_hogar_texto_sinANSI()
            self.__vista.mostrar_info_habs(texto) # mostramos texto
        except Exception as error:
            self.__vista.mostrar_error(str(error)) # error (ventana error de windows)
