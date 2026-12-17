from libs.ficheros_lib import fichManager
from libs.hogarDisps import Hogar
from libs.bombilla import Bombilla
from libs.ac import AC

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
        # añadir dispositivo
        self.__vista.pushButton_AniadirDisp.clicked.connect(self.add_dispositivo)
        # intensidad
        self.__vista.pushButton_CambiarIntensidad.clicked.connect(self.cambiar_intensidad)
        # añadir habitacion
        self.__vista.pushButton_addHabi.clicked.connect(self.add_habitacion)
        # borrar habitacion
        self.__vista.pushButton_quitarHabi.clicked.connect(self.quitar_habitacion)
        # activar botones #
        self.__vista.listDispositivos.currentTextChanged.connect(self.actualizar_botones_dispositivo)

    # Funciones botones #

    def actualizar_botones_dispositivo(self, nombre_disp): # para activar los botones de dispositivos
        hay_dispositivo = (nombre_disp != "")  # true si hay uno seleccionado (es un srt con letras), false si no
        self.__vista.activar_botones_dispositivos(hay_dispositivo)

    # la implementacion de activar el boton de eliminar habitacion esta abajo en mostrar habitaciones #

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
            # Refrescamos texto habitaciones
            texto_habs = self.__modelo.mostrar_texto_habitacion_unica_sinANSI(nombre_hab)  # obtenemos info hab
            self.__vista.mostrar_info_habs(texto_habs)  # display hab en cuadro texto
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
            # Refrescamos texto dispositivos
            dispositivos = self.__modelo.get_nombres_dispositivos(nombre_hab)
            self.__vista.mostrar_lista_dispositivos(dispositivos)
            # Refrescamos texto habitaciones
            texto_habs = self.__modelo.mostrar_texto_habitacion_unica_sinANSI(nombre_hab)  # obtenemos info hab
            self.__vista.mostrar_info_habs(texto_habs)  # display hab en cuadro texto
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
            # Refrescamos texto dispositivos
            dispositivos = self.__modelo.get_nombres_dispositivos(nombre_hab)
            self.__vista.mostrar_lista_dispositivos(dispositivos)
            # Refrescamos texto habitaciones
            texto_habs = self.__modelo.mostrar_texto_habitacion_unica_sinANSI(nombre_hab)  # obtenemos info hab
            self.__vista.mostrar_info_habs(texto_habs)  # display hab en cuadro texto
        except Exception as error:
            self.__vista.mostrar_error(str(error))

    def add_dispositivo(self):
        nombre_hab = self.__vista.get_habitacion_seleccionada()
        tipo_disp = self.__vista.pedir_tipo_dispositivo()
        if tipo_disp == "":
            return  # no hay error simplemente no quiere hacerlo
        nombre_disp = self.__vista.pedir_texto_dispositivo("Introduzca el dato", "¿Nombre del dispositivo?")
        if nombre_disp == "":
            self.__vista.mostrar_error("Error: debes escribir un nombre válido")
            return
        if nombre_disp in self.__modelo.get_nombres_dispositivos(nombre_hab): # puede haber un duplicado
            raise Exception("Error: ya existe un dispositivo con ese nombre en esta habitación")
        desc_disp = self.__vista.pedir_texto_dispositivo("Introduzca el dato", "¿Descripción del dispositivo?")
        try:
            if tipo_disp == "Bombilla":
                disp = Bombilla(nombre_disp, desc_disp)
            else:
                disp = AC(nombre_disp, desc_disp)
            self.__modelo.add_dispositivo(nombre_hab, disp) # añadimos
            # Refrescamos texto dispositivos
            dispositivos = self.__modelo.get_nombres_dispositivos(nombre_hab)
            self.__vista.mostrar_lista_dispositivos(dispositivos)
            # Refrescamos texto habitaciones
            texto_habs = self.__modelo.mostrar_texto_habitacion_unica_sinANSI(nombre_hab)  # obtenemos info hab
            self.__vista.mostrar_info_habs(texto_habs)  # display hab en cuadro texto
        except Exception as error:
            self.__vista.mostrar_error(str(error))

    def cambiar_intensidad(self):
        nombre_hab = self.__vista.get_habitacion_seleccionada()
        nombre_disp = self.__vista.get_dispositivo_seleccionado()
        if nombre_disp == "":
            self.__vista.mostrar_error("Error: debes seleccionar un dispositivo")
            return
        try:
            disp = self.__modelo.get_dispositivo(nombre_hab, nombre_disp) # obtenemos objeto disp
            int_actual = disp.get_nivelIntensidad() # obtenemos intensidad
            int_max = disp.get_maxIntensidad() # max
            int_min = disp.get_minIntensidad() # max
            int_nueva = self.__vista.cambiar_intensidad(int_actual, int_max, int_min) # cambiamos
            disp.set_nivelIntensidad(int_nueva) # asignamos
            # Refrescamos texto dispositivos
            dispositivos = self.__modelo.get_nombres_dispositivos(nombre_hab)
            self.__vista.mostrar_lista_dispositivos(dispositivos)
            # Refrescamos texto habitaciones
            texto_habs = self.__modelo.mostrar_texto_habitacion_unica_sinANSI(nombre_hab)  # obtenemos info hab
            self.__vista.mostrar_info_habs(texto_habs)  # display hab en cuadro texto
        except Exception as error:
            self.__vista.mostrar_error(str(error))

    def add_habitacion(self):
        nombre_hab = self.__vista.pedir_nombre_habitacion()
        if nombre_hab == "":
            return
        try:
            self.__modelo.crear_habitacion(nombre_hab)
            self.__vista.activar_guardar() # para poder crear ficheros sin cargar nada
            # Refrescamos texto habitaciones
            texto_habs = self.__modelo.mostrar_texto_habitacion_unica_sinANSI(nombre_hab)  # obtenemos info hab
            self.__vista.mostrar_info_habs(texto_habs)  # display hab en cuadro texto
            # Refrescamos texto lista habitaciones
            habitaciones = self.__modelo.get_nombres_habitaciones()  # lista nombres
            self.__vista.mostrar_lista_habitaciones(habitaciones)  # mostramos lista

        except Exception as error:
            self.__vista.mostrar_error(str(error))

    def quitar_habitacion(self):
        nombre_hab = self.__vista.get_habitacion_seleccionada()
        if nombre_hab == "":
            self.__vista.mostrar_error("Error: debes seleccionar una habitación")
            return
        usuarioOK = self.__vista.pedir_confirmacion(nombre_hab) # usuario dice que si o no?
        if usuarioOK == True: # si el usuario quiere seguir (pulsa ok)
            try:
                self.__modelo.quitar_habitacion(nombre_hab)
                # Refrescamos texto lista habitaciones
                habitaciones = self.__modelo.get_nombres_habitaciones()  # lista nombres
                self.__vista.mostrar_lista_habitaciones(habitaciones)  # mostramos lista
            except Exception as error:
                self.__vista.mostrar_error(str(error))
        else:
            return # salimos si el usuario dice que ño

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
            self.__vista.activar_botones_habitaciones(False)  # ninguna habitacion, apagamos botones
            return
        try:
            # ventana superior #
            texto = self.__modelo.mostrar_texto_habitacion_unica_sinANSI(nombre_hab) # obtenemos info hab
            self.__vista.mostrar_info_habs(texto) # display hab en cuadro texto
            # ventana inferior #
            dispositivos = self.__modelo.get_nombres_dispositivos(nombre_hab) # obtenemos disps
            self.__vista.mostrar_lista_dispositivos(dispositivos) # display disps en cuadro texto
            # botones #
            self.__vista.activar_botones_habitaciones(True)  # hay habitacion, encendemos botones
        except Exception as error:
            self.__vista.mostrar_error(str(error))
