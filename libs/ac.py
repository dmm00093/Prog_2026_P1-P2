# Libreria: (Clase: AC) Control y parametrización Aire Acondicionado
# Autor: dmm00093@red.ujaen.es
# Funcion: Gestion de AC
# Funcionalidades:
"""
    - Conocer la temperatura ambiente.
    - Poder cambiar la temperatura del aire acondicionado.
    - Poder cambiar la fuerza del aire.
    - Conocer si está apagado o encendido.
    - Debemos poder apagarlo y encenderlo.
    - Pueda activar/desactivar el modo ahorro energético (tecnología inverter).
    - Pueda obtener una descripción del dispositivo (marca, modelo, etc.).
"""

from libs.ansi_colores import Color
from libs.dispositivo import Dispositivo

class AC(Dispositivo):

    __cont = 0 # contador generico privado (correción de la versión anterior)

    def __init__(self, nombre, descripcion, estado = False, intensidad = 100,
                 tamb=25, temp=22, fuerza=50, ahorro=False):

        # Herencia AC de dispositivo
        super().__init__(nombre=nombre, descripcion = descripcion, estado = estado, nivelIntensidad = intensidad,
                         maxIntensidad = 100)

        # creacion de atributo contador para tener nuestra lista de bombillas enumerada.
        self.__idAC = "Aire Acondicionado" + str(AC.__cont)
        AC.__cont += 1

        # atributos
        self.__tamb = tamb
        self.__temp = temp
        self.__fuerza = fuerza
        self.__ahorro = ahorro

    # herencia de dispositivo en sus metodos abstractos #

    def aumentarIntensidad(self, incremento = 10):

        if incremento < 0:
            raise ValueError("El incremento no puede ser negativo.")
        else:
            intensidadFinal = self.get_nivelIntensidad() + incremento
            # usamos get nivel intensidad que hereda de dispositivo, ac y bombilla no tienen atributo intensidad
            # uso los metodos de dispositivo
            if intensidadFinal > self.get_maxIntensidad():
                raise ValueError("La intensidad no puede ser mayor que el umbral máximo.")

            self.set_nivelIntensidad(intensidadFinal)

    def disminuirIntensidad(self, decremento = 10):

        if decremento < 0:
            raise ValueError("El decremento no puede ser negativo.")
        else:
            intensidadFinal = self.get_nivelIntensidad() - decremento

            if intensidadFinal < self.get_minIntensidad():
                raise ValueError("La intensidad no puede ser menor que el umbral mínimo.")

            self.set_nivelIntensidad(intensidadFinal)

    # metodos get y set #

    def get_idAC(self): # hemos metido otro nuevo atributo a la clase, nuevo get.

        return self.__idAC

    def set_tamb(self, tamb2):

        self.__tamb = tamb2
        return 0

    def get_tamb(self):

        return self.__tamb

    def set_temp(self, temp):

        if temp < 10 or temp > 30: # Temperaturas límite de la máquina

            self.__temp = 21
            return -1 # ERROR = 1 asigna valor por defecto

        else:

            self.__temp = temp
            return 0 # valido

    def get_temp(self):

        return self.__temp

    def set_fuerza(self, fuerza):

        if fuerza <= 0 or fuerza > 100:

            self.__fuerza = 50
            return -1 # ERROR = 1 asigna valor por defecto, mayor que 100 o menor que 0

        else:

            self.__fuerza = fuerza
            return 0 # valido

    def get_fuerza(self):

        return self.__fuerza

    def set_ahorro(self, ahorro):

        self.__ahorro = ahorro
        return 0

    def get_ahorro(self):

        return self.__ahorro

    def consultar_params_texto(self):

        """
        Funcion EXPLICITAMENTE para devolver TEXTO POR PANTALLA.
        Crea y devuelve un STRING con todos los parametros que muestra por texto en pantalla.
        """

        # formato -> fstrings, no me gustan, pero quedan muy bien
        # def consultar_params_texto -> mismo nombre en todos los dispositivos
        # facilita mostrar información en hogar

        # --- mismo formato que en bombilla.py --- #

        if self.get_estado():
            display = "ON"
        else:
            display = "OFF"

        if self.__ahorro:
            display2 = "ON"
        else:
            display2 = "OFF"

        # self.get_nombre y self.get_descripcion usados por la herencia
        texto = (
            f"{Color.AZUL.value}{Color.NEGRITA.value}Parámetros de {self.get_nombre()} :{Color.RESET.value}\n"
            f"Temperatura ambiente (ºC): {self.__tamb}\n"
            f"Temperatura programada (ºC): {self.__temp}\n"
            f"Fuerza (%): {self.__fuerza}\n"
            f"Estado: {display}\n"
            f"¿Modo ahorro activo?: {display2}\n"
            f"Descripción: {self.get_descripcion()}\n"
        )

        return texto

    def consultar_params_texto_sinANSI(self):

        """
        Funcion EXPLICITAMENTE para devolver TEXTO POR PANTALLA.
        Crea y devuelve un STRING con todos los parametros que muestra por texto en pantalla.
        sin ansi por logs
        """

        if self.get_estado():
            display = "ON"
        else:
            display = "OFF"

        if self.__ahorro:
            display2 = "ON"
        else:
            display2 = "OFF"

        # self.get_nombre y self.get_descripcion usados por la herencia
        texto = (
            f"Parámetros de {self.get_nombre()} :\n"
            f"Temperatura ambiente (ºC): {self.__tamb}\n"
            f"Temperatura programada (ºC): {self.__temp}\n"
            f"Fuerza (%): {self.__fuerza}\n"
            f"Estado: {display}\n"
            f"¿Modo ahorro activo?: {display2}\n"
            f"Descripción: {self.get_descripcion()}\n"
        )

        return texto