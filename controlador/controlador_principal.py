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
        nomFich = self.__vista.lineEdit_TextoNomFich.text()
        try:
            self.__modelo = fichManager.cargar_datos_v2(nomFich)
            texto = self.__modelo.mostrar_hogar_texto_sinANSI()
            self.__vista.textEdit_TextoInfHabs.setPlainText(texto)
        except Exception as error:
            print(type(error).__name__, error)
