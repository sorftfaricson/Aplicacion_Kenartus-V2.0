from PyQt5.QtWidgets import QSpacerItem,QDoubleSpinBox,QDateEdit,QSpinBox,QSlider,QSizePolicy,QTextEdit,QComboBox, QCheckBox, QApplication, QMainWindow, QLabel, QHBoxLayout, QLineEdit, QPushButton, QVBoxLayout, QWidget, QMessageBox, QDesktopWidget, QTabWidget
from PyQt5.QtGui import QPixmap , QIcon, QMovie
from PyQt5.QtCore import QTimer, Qt,QSize ,QDate
from PyQt5.QtMultimedia import QSound
import subprocess
from time import sleep

import sys
import serial
import os
from PyQt5.QtWidgets import QFileDialog
import serial.tools.list_ports

valorSec = 10

class VentanaPortada(QMainWindow):
    """Ventana inicial que se muestra por 3 segundos."""
    def __init__(self):
        super().__init__()
        
        
        self.setWindowTitle("Portada")
        self.setGeometry(100, 100, 600, 400)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setWindowFlags(self.windowFlags() | Qt.FramelessWindowHint)
        self.centrar_ventana()

        self.setMinimumSize(500, 300)
        #self.setMaximumSize(800, 500)
        self.setWindowIcon(QIcon("imagenes/2sf.png"))  # Cambia esto por la ruta de tu archivo de ícono


        # Crear un QLabel para la imagen de fondo
        self.label_fondo = QLabel(self)
        self.label_fondo.setGeometry(0, 0, self.width(), self.height())
        self.label_fondo.setScaledContents(True)  # Ajustar la imagen al tamaño del QLabel

        pixmap = QPixmap("imagenes/2sf.png")  # Cambia esto por la ruta de tu imagen
        self.label_fondo.setPixmap(pixmap)

        self.setCentralWidget(self.label_fondo)
        

        # Configurar un temporizador para cerrar la ventana después de 3 segundos
        QTimer.singleShot(0, self.centrar_ventana)
        QTimer.singleShot(2000, self.cambiar_a_login)
    
    def resizeEvent(self, event):
        """Actualizar el tamaño de la imagen cuando se redimensione la ventana."""
        self.label_fondo.setGeometry(0, 0, self.width(), self.height())
        super().resizeEvent(event)

    def cambiar_a_login(self):
        """Cierra la ventana de portada y abre la ventana de login."""
        self.close()
        self.ventana_login = VentanaLogin()
        self.ventana_login.show()

    def centrar_ventana(self):
        qr = self.frameGeometry()
        cp = QDesktopWidget().availableGeometry().center()
        qr.moveCenter(cp)
        self.move(qr.topLeft())



class VentanaLogin(QMainWindow):
    """Ventana de login con usuario y contraseña."""
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Acceso")
        self.setGeometry(100, 100, 600, 400)
        #self.setStyleSheet("background-color:white;")
        self.setMinimumSize(400, 250)
        #self.setMaximumSize(800, 500)
        self.centrar_ventana()
        self.setWindowIcon(QIcon("imagenes/2sf.png"))

        self.label_fondito = QLabel(self)
        self.label_fondito.setGeometry(0, 0, self.width(), self.height())
        self.label_fondito.setScaledContents(True)  # Ajustar la imagen al tamaño del QLabel


        pixmap = QPixmap("imagenes/kenartus.png")  # Cambia esto por la ruta de tu imagen
        self.label_fondito.setPixmap(pixmap)

        self.setCentralWidget(self.label_fondito)
        

        # Widgets
        self.label_usuario = QLabel("Usuario:", self)
        self.label_usuario.setStyleSheet("color: white; font-weight: bold; font-size: 14px;")
        self.textbox_usuario = QLineEdit(self)

        self.label_password = QLabel("Contraseña:", self)
        self.label_password.setStyleSheet("color: white; font-weight: bold; font-size: 14px;")

        self.textbox_password = QLineEdit(self)
        self.textbox_password.setEchoMode(QLineEdit.Password)  # Ocultar texto de la contraseña
        self.textbox_password.setStyleSheet("color: black; font-weight: bold; font-size: 14px;")

        self.boton_login = QPushButton("Iniciar Sesión", self)
        self.boton_login.clicked.connect(self.verificar_datos)
        self.boton_login.setStyleSheet("color: black; font-weight: bold; font-size: 14px;")
        self.ajustarCosas()

    def centrar_ventana(self):
        qr = self.frameGeometry()
        cp = QDesktopWidget().availableGeometry().center()
        qr.moveCenter(cp)
        self.move(qr.topLeft())
    
    def verificar_datos(self):
        """Verifica si los datos ingresados son correctos."""
        usuario = self.textbox_usuario.text()
        password = self.textbox_password.text()

        if usuario == "eric" and password == "1234":
            self.close()
            self.ventana_bienvenida = VentanaBienvenida()
            self.ventana_bienvenida.show()
        else:
            QMessageBox.warning(self, "Error", "Datos incorrectos")

    def resizeEvent(self, event):
        """Actualizar el tamaño de la imagen cuando se redimensione la ventana."""
        self.label_fondito.setGeometry(0, 0, self.width(), self.height())
        super().resizeEvent(event)
        self.ajustarCosas()

    def ajustarCosas(self):

        ancho = self.width() #obtiene el ancho del tab
        alto = self.height() #obtiene el alto del tab

        anchoElemento = int(ancho * 0.2) #tamaño del boton en x con base en el ancho del tab
        altoElemento = int(alto * 0.1) #tamaño del boton en y con base en el alto del tab

        pos_x = int(ancho * 0.1 - anchoElemento/3)
        pos_y = int(alto * 0.4 - altoElemento/2)
        self.label_usuario.setGeometry(pos_x, pos_y, anchoElemento, altoElemento)

        pos_x = int(ancho * 0.1 - anchoElemento/3)
        pos_y = int(alto * 0.5 - altoElemento/2)
        self.textbox_usuario.setGeometry(pos_x, pos_y, int(ancho*0.4),int(alto*0.1) )

        pos_x = int(ancho * 0.1 - anchoElemento/3)
        pos_y = int(alto * 0.6 - altoElemento/2)
        self.label_password.setGeometry(pos_x, pos_y,anchoElemento * 2, altoElemento) 

        pos_x = int(ancho * 0.1 - anchoElemento/3)
        pos_y = int(alto * 0.7 - altoElemento/2)
        self.textbox_password.setGeometry(pos_x, pos_y,int(ancho*0.4),int(alto*0.1))

        pos_x = int(ancho * 0.1 - anchoElemento/3)
        pos_y = int(alto * 0.85 - altoElemento/2)
        self.boton_login.setGeometry(pos_x, pos_y, int(ancho*0.3),int(alto*0.1))


class VentanaBienvenida(QMainWindow):
    """Ventana final que muestra un mensaje de bienvenida."""
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Bienvenido")
        self.setGeometry(100, 100, 800, 600)
        self.setMinimumSize(700, 450)
        #self.setMaximumSize(1080, 800)
        self.centrar_ventana()
        self.setWindowIcon(QIcon("imagenes/2sf.png"))

        # Crear el tab dentro de la pestaña
        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)

        self.tabBienvenida = QWidget()
        self.tabConexion = QWidget()
        self.tabControl = QWidget()
        self.tabDatos = QWidget()
        self.tabMultimedia = QWidget()
        self.tabAjustes = QWidget()
        
        
        # Agregar las pestañas al QTabWidget
        self.tabs.addTab(self.tabBienvenida, "Bienvenida")
        self.tabs.addTab(self.tabConexion, "Conexion")
        self.tabs.addTab(self.tabControl, "Control")
        self.tabs.addTab(self.tabDatos, "Datos")
        self.tabs.addTab(self.tabMultimedia, "Multimedia")
        self.tabs.addTab(self.tabAjustes, "Ajustes")
        

        self.tabs.currentChanged.connect(self.on_tab_change)

        # Agregar las pestañas
        self.agregar_pagina1()
        self.agregar_pagina2()
        self.agregar_pagina3()
        self.agregar_pagina4()
        self.agregar_pagina6()
        self.agregar_pagina5()
        

        self.centrar_ventana()  # Centra la ventana en el escritorio

        QTimer.singleShot(10, self.ajuste_inicial)

        # Agregar las pestañas al QTabWidget
    def ajuste_inicial(self):
        """Ajusta la posición inicial de todos los elementos."""
        #self.ajustarComponentesTab3()
        #self.ajustarComponentesTab2()
        self.ajustarComponentesTab1()
        #self.ajustar_labels()
   
    def resizeEvent(self, event):
        """Se ejecuta cuando la ventana cambia de tamaño."""
        super().resizeEvent(event)
        self.ajustarComponentesTab3()
        self.ajustarComponentesTab2()
        self.ajustarComponentesTab5()
        self.ajustarComponentesTab4()
        self.ajustarComponentesTab1()
        self.ajustarComponentesTab6()
        #

        

    def on_tab_change(self, index):
        """Se ejecuta cuando cambia la pestaña activa."""
        if index == 0:  
            self.ajustarComponentesTab3()
            self.ajustarComponentesTab2()
            self.ajustarComponentesTab5()
            self.ajustarComponentesTab4()
            self.ajustarComponentesTab1()
            self.ajustarComponentesTab6()
        elif index == 1:  
            self.ajustarComponentesTab3()
            self.ajustarComponentesTab2()
            self.ajustarComponentesTab5()
            self.ajustarComponentesTab4()
            self.ajustarComponentesTab1()
            self.ajustarComponentesTab6()
        elif index == 2:  
            self.ajustarComponentesTab3()
            self.ajustarComponentesTab2()
            self.ajustarComponentesTab5()
            self.ajustarComponentesTab4()
            self.ajustarComponentesTab1()
            self.ajustarComponentesTab6()
        elif index == 3:  
            self.ajustarComponentesTab3()
            self.ajustarComponentesTab2()
            self.ajustarComponentesTab5()
            self.ajustarComponentesTab4()
            self.ajustarComponentesTab1()
            self.ajustarComponentesTab6()
        elif index == 4:  
            self.ajustarComponentesTab3()
            self.ajustarComponentesTab2()
            self.ajustarComponentesTab5()
            self.ajustarComponentesTab4()
            self.ajustarComponentesTab1()
            self.ajustarComponentesTab6()
        elif index == 5:
            self.ajustarComponentesTab6()
            self.ajustarComponentesTab3()
            self.ajustarComponentesTab2()
            self.ajustarComponentesTab5()
            self.ajustarComponentesTab4()
            self.ajustarComponentesTab1()
    
    


################################################
    def agregar_pagina1(self):
        #self.label_por = QLabel(self.tabBienvenida)
        #self.label_por.setGeometry(0, 0, self.tabBienvenida.width(), self.tabBienvenida.height())
        #self.label_por.setScaledContents(True)  # Ajustar la imagen al tamaño del QLabel
        #pixmap = QPixmap("fondo4.jpg")  # Cambia esto por la ruta de tu imagen
        #self.label_por.setPixmap(pixmap)

        self.label_gif = QLabel(self.tabBienvenida)
        self.label_gif.setGeometry(0, 0, self.tabBienvenida.width(), self.tabBienvenida.height())
        self.label_gif.setScaledContents(True)
        self.movie = QMovie("imagenes/IrS.gif")
        self.label_gif.setMovie(self.movie)
        self.movie.start()

        #self.setCentralWidget(self.label_gif)

        
        self.label_bienvenida = QLabel("Bienvenido al sistema de control de Kenartus \n La estrella mas brillante en el cielo", self.tabBienvenida)
        self.label_bienvenida.setAlignment(Qt.AlignCenter)  # Centrar texto horizontal y verticalmente
        self.label_bienvenida.setStyleSheet("font-size: 25px; font-weight: bold; color: white;")
        #self.label_bienvenida.setAlignment( Qt.AlignTop | Qt.AlignHCenter)
        # NUEVO: Label para la imagen debajo del texto

        self.label_imagen_bienvenida = QLabel(self.tabBienvenida)
        pixmap = QPixmap("imagenes/2sf.png")  # Cambia por la ruta de tu imagen
        self.label_imagen_bienvenida.setPixmap(pixmap)
        self.label_imagen_bienvenida.setAlignment(Qt.AlignCenter)
        self.label_imagen_bienvenida.setScaledContents(True)
        self.label_imagen_bienvenida.setMaximumSize(120,240)  # Ajusta el alto según tu imagen

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)  # Centrar todo el contenido del layout
        layout.addStretch()  # Espacio arriba
        layout.addWidget(self.label_bienvenida,alignment=Qt.AlignCenter)  # Centrar el texto
        
        layout.addWidget(self.label_imagen_bienvenida,alignment=Qt.AlignCenter)  # Centrar la imagen
        layout.addStretch()  # Espacio abajo
        #layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))
        self.tabBienvenida.setLayout(layout)
        QSound.play("sonidos/brillosound.wav")

        self.ajustarComponentesTab1()

    def ajustarComponentesTab1(self):
        anchoTab1 = self.tabBienvenida.width()
        altoTab1 = self.tabBienvenida.height()

        self.label_gif.setGeometry(0, 0,anchoTab1,altoTab1)

        #ancho = int(self.tabBienvenida.width() * 0.1)   # 10% del ancho del tab
        #alto = int(self.tabBienvenida.height() * 0.3)   # 30% del alto del tab
        anchito = int(anchoTab1 * 0.5)  # 10% del ancho del tab
        altito = int(altoTab1 * 0.5)  # 30% del alto del tab
        self.label_imagen_bienvenida.setFixedSize(anchito, altito)


################################################
    def agregar_pagina2(self):

        #self.label_fondo4 = QLabel(self.tabDatos)
        #self.label_fondo4.setGeometry(0, 0, self.tabDatos.width(), self.tabDatos.height())
        #self.label_fondo4.setScaledContents(True)  # Ajustar la imagen al tamaño del QLabel
        #pixmap = QPixmap("imm.png")  # Cambia esto por la ruta de tu imagen
        #self.label_fondo4.setPixmap(pixmap)
        self.tabConexion.setStyleSheet("background-color: white; color: black;")

        self.defen = QLabel(self.tabConexion)
        pixmap = QPixmap("imagenes/2sf.png")  # Cambia esto por la ruta de tu imagen
        self.defen.setPixmap(pixmap)

        arduinoCode = """Bienvenido a Kenartus:
        Kenartus es un robot cartesiano que te permite ofrecer rehabilitacion de niños , jovenes y adultos con problemas de movilidad. Con este software podrás controlar el movimiento del robot, ajustar su velocidad y monitorear su desempeño en tiempo real. ¡Explora las diferentes funciones y descubre todo lo que Kenartus tiene para ofrecer!
        
        Primer paso: , selecciona el puerto serial del robot , para ello conecta el cable AB o sincroniza el bluetooth y luego haz click en el boton "Actualizar Puertos". Luego selecciona el puerto que corresponda al robot y haz click en "Conectar". Una vez conectado , podrás controlar el robot desde la pestaña "Control" y monitorear su desempeño desde la pestaña "Datos".
        
        Segundo paso: En la pestaña "Control" encontrarás diferentes opciones para mover el robot. Puedes usar los botones de dirección para moverlo en las direcciones X, Y y Z, o ajustar la velocidad de movimiento con incrementadores y decrementadores.

        Tercer paso: En la pestaña "Datos" podrás monitorear en tiempo real la posición y velocidad del robot, así como otros datos relevantes para su funcionamiento. Asegúrate de revisar esta sección regularmente para asegurarte de que el robot esté funcionando correctamente y para realizar ajustes si es necesario.
        
        Ultimo paso: Esta interfaz ofrece una seccion de entretenimiento para ver videos y escuchar musica desde tu computadora. ¡Disfruta de tu experiencia con Kenartus y no dudes en explorar todas las funciones que ofrece este software!
        
        """

        self.texto = QTextEdit(self.tabConexion)
        self.texto.setReadOnly(True)  # Hace que el texto sea ineditable
        self.texto.setText(arduinoCode)  # Establece el contenido

        
        ###Agregar un fondo
        self.label_puerto = QLabel("Puerto:", self.tabConexion)

        self.combo_box = QComboBox(self.tabConexion)

        self.boton_copiar = QPushButton("copiar", self.tabConexion)
        self.boton_copiar.clicked.connect(self.copiar_cuadro)

        self.boton_actualizar = QPushButton("Actualizar Puertos", self.tabConexion)
        self.boton_actualizar.clicked.connect(self.actualizar_puertos)

        self.boton_conectar = QPushButton("Conectar", self.tabConexion)
        self.boton_conectar.clicked.connect(self.conectar_puerto)

        self.boton_desconectar = QPushButton("Desconectar", self.tabConexion)
        self.boton_desconectar.setEnabled(False)
        self.boton_desconectar.clicked.connect(self.desconectar_puerto)

        self.boton_enviar = QPushButton("Enviar",self.tabConexion)
        self.boton_enviar.setProperty("caracter", "A")
        self.boton_enviar.setEnabled(False)
        self.boton_enviar.clicked.connect(self.enviar_caracter)

        self.label_puerto.setStyleSheet("font-size: 15px; font-weight: bold; ")
        #self.combo_box.setStyleSheet("background-color: white ;color: black; font-weight: bold; font-size: 12px;")
        #self.boton_actualizar.setStyleSheet("background-color: white; color: black; font-weight: bold; font-size: 12px;")
        #self.boton_conectar.setStyleSheet("background-color: white; color: black; font-weight: bold; font-size: 12px;")
        #self.boton_desconectar.setStyleSheet("background-color: white; color: black; font-weight: bold; font-size: 12px;")
        #self.boton_enviar.setStyleSheet("background-color: white; color: black; font-weight: bold; font-size: 12px;")

        self.actualizar_puertos()
        self.ajustarComponentesTab2()

    def ajustarComponentesTab2(self):

        anchoTab2 = self.tabConexion.width() #obtiene el ancho del tab
        altoTab2 = self.tabConexion.height() #obtiene el alto del tab

        anchoImg = int(anchoTab2 * 0.2) #tamaño del boton en x con base en el ancho del tab
        altoImg = int(altoTab2 * 0.2)

        pos_x = int(anchoTab2 * 0.5 - anchoImg/2)
        pos_y = int(altoTab2 * 0.1 - altoImg/2)
        self.defen.setGeometry(pos_x, pos_y, anchoImg, altoImg)
        self.defen.setScaledContents(True)

        anchoElemento = int(anchoTab2 * 0.2) #tamaño del boton en x con base en el ancho del tab
        altoElemento = int(altoTab2 * 0.1) 

        pos_x = int(anchoTab2 * 0.2 - anchoElemento/2)
        pos_y = int(altoTab2 * 0.4 - altoElemento/2)
        self.texto.setGeometry(pos_x, pos_y, int(anchoElemento*4), int(altoElemento*3))

        pos_x = int(anchoTab2 * 0.1 - anchoElemento/2)
        pos_y = int(altoTab2 * 0.7 - altoElemento/2)
        self.label_puerto.setGeometry(pos_x, pos_y, anchoElemento, altoElemento)

        pos_x = int(anchoTab2 * 0.2 - anchoElemento/2)
        pos_y = int(altoTab2 * 0.7 - altoElemento/2)
        self.combo_box.setGeometry(pos_x, pos_y, anchoElemento,altoElemento )

        pos_x = int(anchoTab2 * 1 - anchoElemento/1)
        pos_y = int(altoTab2 * 0.35 - altoElemento/2)
        self.boton_copiar.setGeometry(pos_x, pos_y,int(anchoElemento/2), int(altoElemento/2))

        pos_x = int(anchoTab2 * 0.5 - anchoElemento/1)
        pos_y = int(altoTab2 * 0.7 - altoElemento/2)
        self.boton_actualizar.setGeometry(pos_x, pos_y,anchoElemento, altoElemento) 

        pos_x = int(anchoTab2 * 0.6 - anchoElemento/2)
        pos_y = int(altoTab2 * 0.7 - altoElemento/2)
        self.boton_conectar.setGeometry(pos_x, pos_y,anchoElemento ,altoElemento)

        pos_x = int(anchoTab2 * 0.8 - anchoElemento/2)
        pos_y = int(altoTab2 * 0.7 - altoElemento/2)
        self.boton_desconectar.setGeometry(pos_x, pos_y, anchoElemento, altoElemento)

        pos_x = int(anchoTab2 * 0.2 - anchoElemento/2)
        pos_y = int(altoTab2 * 0.8 - altoElemento/2)
        self.boton_enviar.setGeometry(pos_x, pos_y, anchoElemento, altoElemento)

        

    def actualizar_puertos(self):
        self.combo_box.clear()
        puertos = serial.tools.list_ports.comports()
        for puerto in puertos:
            self.combo_box.addItem(puerto.device)

    def conectar_puerto(self):
        #Conecta al puerto seleccionado.
        puerto_seleccionado = self.combo_box.currentText()
        if puerto_seleccionado:
            try:
                self.serial_port = serial.Serial(puerto_seleccionado, baudrate=9600, timeout=1)
                #self.serial_port.open()
                self.boton_conectar.setEnabled(False)
                self.boton_desconectar.setEnabled(True)
                self.boton_enviar.setEnabled(True)
                QMessageBox.information(self, "Conexión Exitosa", f"Conectado al puerto {puerto_seleccionado}")
            except serial.SerialException as e:
                QMessageBox.critical(self, "Error", f"No se pudo conectar al puerto: {e}")
        else:
            QMessageBox.warning(self, "Advertencia", "No hay ningún puerto seleccionado.")   

    def desconectar_puerto(self):
        #Desconecta del puerto serial.
        if self.serial_port and self.serial_port.is_open:
            self.serial_port.write(b'a')
            self.serial_port.close()
            self.serial_port = None
            self.boton_conectar.setEnabled(True)
            self.boton_desconectar.setEnabled(False)
            self.boton_enviar.setEnabled(False)
            QMessageBox.information(self, "Desconexión", "Puerto desconectado exitosamente.")

    def enviar_caracter(self,valor):
        #Envía un carácter al puerto serial.
        if self.serial_port and self.serial_port.is_open:
            try:
                self.serial_port.write(valor.encode())  # Envía el carácter 'A'
            except serial.SerialException as e:
                QMessageBox.critical(self, "Error", f"No se pudo enviar el carácter: {e}")
        else:
            QMessageBox.warning(self, "Advertencia", "No hay conexión activa con el puerto.")

    def copiar_cuadro(self):
        clipboard = QApplication.clipboard() # Obtiene una referencia al portapapeles
        if isinstance(self.texto, QTextEdit):
            # Si self.texto es un QTextEdit, usa toPlainText()
            clipboard.setText(self.texto.toPlainText())
        elif isinstance(self.texto, QLabel):
            # Si self.texto es un QLabel, usa text()
            clipboard.setText(self.texto.text())
        QMessageBox.information(self, "Copiado", "Texto copiado al portapapeles.")
#################################################
    def agregar_pagina3(self):
        self.nordico = QLabel(self.tabControl)
        pixmap = QPixmap("imagenes/2sf.png")  # Cambia esto por la ruta de tu imagen
        self.nordico.setPixmap(pixmap)
        
        #self.tabControl.setStyleSheet("background-color: white; color: black;")

        self.labelRutinas = QLabel("Rutinas:", self.tabControl)
        
        self.labelPierna = QLabel("Pierna", self.tabControl)

        self.labelBrazo = QLabel("Brazo", self.tabControl)

        self.labelCaminador = QLabel("Caminador", self.tabControl)

        self.labelPiernaSentado = QLabel("Eje. Sentado", self.tabControl)

        self.labelXVelocidad = QLabel("Velocidad X:", self.tabControl)
        self.labelYVelocidad = QLabel("Velocidad Y:", self.tabControl)
        self.labelZVelocidad = QLabel("Velocidad Z:", self.tabControl)

        self.spinbox_x = QSpinBox(self.tabControl)
        self.spinbox_x.setRange(1, 10)
        self.spinbox_x.setValue(1)
        self.spinbox_x.valueChanged.connect(lambda: self.enviar_por_puerto(self.spinbox_x.value(),'t'))

        self.spinbox_y = QSpinBox(self.tabControl)
        self.spinbox_y.setRange(1, 10)
        self.spinbox_y.setValue(1)
        self.spinbox_y.valueChanged.connect(lambda: self.enviar_por_puerto(self.spinbox_y.value(),'u'))

        self.spinbox_z = QSpinBox(self.tabControl)
        self.spinbox_z.setRange(1, 10)
        self.spinbox_z.setValue(1)
        self.spinbox_z.valueChanged.connect(lambda: self.enviar_por_puerto(self.spinbox_z.value(),'v'))

        self.checkBox_x = QCheckBox("Seguro X",self.tabControl)
        self.checkBox_x.stateChanged.connect(self.condicionesCkeck)
        self.checkBox_x.setStyleSheet("font-weight: bold; font-size: 15px; ")

        self.checkBox_y = QCheckBox("Seguro Y",self.tabControl)
        self.checkBox_y.stateChanged.connect(self.condicionesCkeck)
        self.checkBox_y.setStyleSheet("font-weight: bold; font-size: 15px; ")

        self.checkBox_z = QCheckBox("Seguro Z",self.tabControl)
        self.checkBox_z.stateChanged.connect(self.condicionesCkeck)
        self.checkBox_z.setStyleSheet("font-weight: bold; font-size: 15px; ")

        self.BtnRutinaPierna = QPushButton(self.tabControl)
        pierna1 = QIcon("imagenes/pierna1.png")
        self.BtnRutinaPierna.setIcon(pierna1)
        self.BtnRutinaPierna.setIconSize(self.BtnRutinaPierna.size())
        self.BtnRutinaPierna.clicked.connect(lambda: self.enviar_por_puerto(1,'M'))

        self.BtnRutinaBrazo = QPushButton(self.tabControl)
        brazo1 = QIcon("imagenes/brazo1.png")
        self.BtnRutinaBrazo.setIcon(brazo1)
        self.BtnRutinaBrazo.setIconSize(self.BtnRutinaBrazo.size())
        self.BtnRutinaBrazo.clicked.connect(lambda: self.enviar_por_puerto(2,'M'))

        self.BtnRutinaCaminador = QPushButton(self.tabControl)
        caminador1 = QIcon("imagenes/caminador1.png")
        self.BtnRutinaCaminador.setIcon(caminador1)
        self.BtnRutinaCaminador.setIconSize(self.BtnRutinaCaminador.size())
        self.BtnRutinaCaminador.clicked.connect(lambda: self.enviar_por_puerto(3,'M'))

        self.BtnRutinaPiernaSentado = QPushButton(self.tabControl)
        pierna1 = QIcon("imagenes/piernaSentado1.png")
        self.BtnRutinaPiernaSentado.setIcon(pierna1)
        self.BtnRutinaPiernaSentado.setIconSize(self.BtnRutinaPiernaSentado.size())
        self.BtnRutinaPiernaSentado.clicked.connect(lambda: self.enviar_por_puerto(4,'M'))

        self.BtnDetenerRutina = QPushButton("Detener\nRutina",self.tabControl)
        self.BtnDetenerRutina.clicked.connect(lambda: self.enviar_por_puerto(0,'M'))

        self.BtnResValores = QPushButton("Reestablecer Valores",self.tabControl)
        self.BtnResValores.clicked.connect(lambda: self.funResetearValores())



        #self.progress_slider.sliderMoved.connect(self.set_position)

        #self.BtnY0 = QPushButton("Y+",self.tabControl)
        self.BtnY0 = QPushButton("Y+",self.tabControl)
        self.BtnY0.pressed.connect(lambda: self.enviar_caracter('e'))  # Enviar 'a' al presionar el botón
        self.BtnY0.released.connect(lambda: self.enviar_caracter('d'))  # Enviar 'a' al soltar el botón
        icono_arr = QIcon("imagenes/arriba.png")
        self.BtnY0.setIcon(icono_arr)
        self.BtnY0.setIconSize(self.BtnY0.size())
        
        self.BtnX0 = QPushButton("X-", self.tabControl)
        self.BtnX0.pressed.connect(lambda: self.enviar_caracter('c'))  # Enviar 'a' al presionar el botón
        self.BtnX0.released.connect(lambda: self.enviar_caracter('a'))  # Enviar 'a' al soltar el botón
        icono_izq = QIcon("imagenes/izq.png")
        self.BtnX0.setIcon(icono_izq)
        self.BtnX0.setIconSize(self.BtnX0.size())


        self.BtnX1 = QPushButton("X+",self.tabControl)
        self.BtnX1.pressed.connect(lambda: self.enviar_caracter('b'))  # Enviar 'a' al presionar el botón
        self.BtnX1.released.connect(lambda: self.enviar_caracter('a'))  # Enviar 'a' al soltar el botón
        icono_der = QIcon("imagenes/der.png")
        self.BtnX1.setIcon(icono_der)
        self.BtnX1.setIconSize(self.BtnX1.size())

        self.BtnY1 = QPushButton("Y-", self.tabControl)
        self.BtnY1.pressed.connect(lambda: self.enviar_caracter('f'))  # Enviar 'a' al presionar el botón
        self.BtnY1.released.connect(lambda: self.enviar_caracter('d'))  # Enviar 'a' al soltar el botón
        icono_aba = QIcon("imagenes/abajo.png")
        self.BtnY1.setIcon(icono_aba)
        self.BtnY1.setIconSize(self.BtnY1.size())

        self.BtnZ0 = QPushButton("Z+", self.tabControl)
        self.BtnZ0.pressed.connect(lambda: self.enviar_caracter('h'))  # Enviar 'a' al presionar el botón
        self.BtnZ0.released.connect(lambda: self.enviar_caracter('g'))  # Enviar 'a' al soltar el botón
        icono_izA = QIcon("imagenes/diagonalB.png")
        self.BtnZ0.setIcon(icono_izA)
        self.BtnZ0.setIconSize(self.BtnZ0.size())

        #self.BtnZ1 = QPushButton("Z-", self.tabControl)
        self.BtnZ1 = QPushButton("Z-",self.tabControl)
        self.BtnZ1.pressed.connect(lambda: self.enviar_caracter('i'))  # Enviar 'a' al presionar el botón
        self.BtnZ1.released.connect(lambda: self.enviar_caracter('g'))  # Enviar 'a' al soltar el botón
        icono_deA = QIcon("imagenes/diagonalA.png")
        self.BtnZ1.setIcon(icono_deA)
        self.BtnZ1.setIconSize(self.BtnZ1.size())

        self.BtnW = QPushButton("W",self.tabControl)
        self.BtnW.pressed.connect(lambda: self.enviar_caracter('W'))  # Enviar 'a' al presionar el botón
        self.BtnW.released.connect(lambda: self.enviar_caracter('w'))  # Enviar 'a' al soltar el botón
        icono_cuad = QIcon("imagenes/cuadrado.png")
        self.BtnW.setIcon(icono_cuad)
        self.BtnW.setIconSize(self.BtnW.size())
        #llama a la funcion ajustar_BtnY01s para ajustar la posición de los BtnY01s
        self.ajustarComponentesTab3()

    def funResetearValores(self):
        self.spinbox_x.setValue(1)
        self.spinbox_y.setValue(1)
        self.spinbox_z.setValue(1)
        self.enviar_por_puerto(1, 't')
        sleep(0.01)
        self.enviar_por_puerto(1, 'u')
        sleep(0.01)
        self.enviar_por_puerto(1, 'v')
        sleep(0.01)

    def condicionesCkeck(self):
        if self.checkBox_x.isChecked():
            
            self.enviar_por_puerto(1, '*')
        else:
            self.enviar_por_puerto(0, '*')

        if self.checkBox_y.isChecked():
            
            self.enviar_por_puerto(3, '*')
        else:
            self.enviar_por_puerto(2, '*')

        if self.checkBox_z.isChecked():
            self.enviar_por_puerto(5, '*')
        else:
            self.enviar_por_puerto(4, '*')

    def actualizar_indicador(self, valor):
        self.labelIndicador.setText(str(valor))

    def actualizar_indicador1(self, valor1):
        self.labelIndicador1.setText(str(valor1))
        
    def enviar_por_puerto(self,valorEnviar,caracterFinal):
        #valor = self.progress_slider.value()
        # Convierte el valor a string de 3 dígitos, por ejemplo: 5 -> '005', 42 -> '042', 182 -> '182'
        valor_str = f"{valorEnviar:03d}"
        # Envía cada dígito como carácter individual
        if hasattr(self, 'serial_port') and self.serial_port and self.serial_port.is_open:
            try:
                for digito in valor_str:
                    self.serial_port.write(digito.encode())
                    sleep(0.01) # Pequeña pausa entre envíos para evitar saturar el buffer
                #self.serial_port.write(b'a')
                sleep(0.01)
                self.serial_port.write(caracterFinal.encode())
                sleep(0.01)
                print(f"Enviado valor por slider: {valor_str} con caracter {caracterFinal}")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"No se pudo enviar el mensaje: {e}")
        else:
            QMessageBox.warning(self, "Advertencia", "No hay conexión activa con el puerto.")


    def ajustarComponentesTab3(self):
        """Ajusta la posición de los BtnY01s como control de videojuegos."""

        anchoTab3 = self.tabControl.width()
        altoTab3 = self.tabControl.height()

        ancho_img = int(anchoTab3 * 0.2) #tamaño del boton en x con base en el ancho del tab
        alto_img = int(altoTab3 * 0.2)

        anchoTexto = int(anchoTab3 * 0.1) #tamaño del boton en x con base en el ancho del tab
        altoTexto = int(altoTab3 * 0.1)

        ancho_check = int(anchoTab3 * 0.2) #tamaño del boton en x con base en el ancho del tab
        alto_check = int(altoTab3 * 0.2)


        pos_x = int(anchoTab3 * 0.72 - anchoTexto/2)
        pos_y = int(altoTab3 * 0.1 - altoTexto/2)
        self.labelRutinas.setGeometry(pos_x, pos_y, anchoTexto, altoTexto)

        pos_x = int(anchoTab3 * 0.82 - anchoTexto/2)
        pos_y = int(altoTab3 * 0.2 - altoTexto/2)
        self.labelPierna.setGeometry(pos_x, pos_y, anchoTexto, altoTexto)

        pos_x = int(anchoTab3 * 0.82 - anchoTexto/2)
        pos_y = int(altoTab3 * 0.32 - altoTexto/2)
        self.labelBrazo.setGeometry(pos_x, pos_y, anchoTexto, altoTexto)

        pos_x = int(anchoTab3 * 0.82 - anchoTexto/2)
        pos_y = int(altoTab3 * 0.44 - altoTexto/2)
        self.labelCaminador.setGeometry(pos_x, pos_y, anchoTexto, altoTexto)

        pos_x = int(anchoTab3 * 0.82 - anchoTexto/2)
        pos_y = int(altoTab3 * 0.56 - altoTexto/2)
        self.labelPiernaSentado.setGeometry(pos_x, pos_y, anchoTexto, altoTexto)



        pos_x = int(anchoTab3 * 0.5 - ancho_img/2)
        pos_y = int(altoTab3 * 0.1 - alto_img/2)
        self.nordico.setGeometry(pos_x, pos_y, ancho_img, alto_img)
        self.nordico.setScaledContents(True)

        
        # Tamaño de los BtnY01s
        anchoSpinBox = int(anchoTab3 * 0.1) #tamaño del boton en x con base en el ancho del tab
        altoSpinBox = int(altoTab3 * 0.05) #tamaño del boton en y con base en el alto del tab

        pos_x = int(anchoTab3 * 0.1 - anchoSpinBox/2)
        pos_y = int(altoTab3 * 0.3 - altoSpinBox/2)
        self.labelXVelocidad.setGeometry(pos_x, pos_y, anchoSpinBox, altoSpinBox)

        pos_x = int(anchoTab3 * 0.1 - anchoSpinBox/2)
        pos_y = int(altoTab3 * 0.2 - altoSpinBox/2)
        self.labelYVelocidad.setGeometry(pos_x, pos_y, anchoSpinBox, altoSpinBox)

        pos_x = int(anchoTab3 * 0.1 - anchoSpinBox/2)
        pos_y = int(altoTab3 * 0.1 - altoSpinBox/2)
        self.labelZVelocidad.setGeometry(pos_x, pos_y, anchoSpinBox, altoSpinBox)



        pos_x = int(anchoTab3 * 0.2 - anchoSpinBox/2)
        pos_y = int(altoTab3 * 0.3 - altoSpinBox/2)
        self.spinbox_x.setGeometry(pos_x, pos_y, anchoSpinBox, altoSpinBox)

        pos_x = int(anchoTab3 * 0.2 - anchoSpinBox/2)
        pos_y = int(altoTab3 * 0.2 - altoSpinBox/2)
        self.spinbox_y.setGeometry(pos_x, pos_y, anchoSpinBox, altoSpinBox)

        pos_x = int(anchoTab3 * 0.2 - anchoSpinBox/2)
        pos_y = int(altoTab3 * 0.1 - altoSpinBox/2)
        self.spinbox_z.setGeometry(pos_x, pos_y, anchoSpinBox, altoSpinBox)

        pos_x = int(anchoTab3 * 0.4 - ancho_img/2)
        pos_y = int(altoTab3 * 0.3 - alto_img/2)
        self.checkBox_x.setGeometry(pos_x, pos_y, ancho_check, alto_check)

        pos_x = int(anchoTab3 * 0.4 - ancho_img/2)
        pos_y = int(altoTab3 * 0.2 - alto_img/2)
        self.checkBox_y.setGeometry(pos_x, pos_y, ancho_check, alto_check)

        pos_x = int(anchoTab3 * 0.4 - ancho_img/2)
        pos_y = int(altoTab3 * 0.1 - alto_img/2)
        self.checkBox_z.setGeometry(pos_x, pos_y, ancho_check, alto_check)

        ancho_boton = int(anchoTab3 * 0.1) #tamaño del boton en x con base en el ancho del tab
        alto_boton = int(altoTab3 * 0.1)
        # Ajustar cada botón individualmente
        # Botón A (Superior)
        
        pos_x = int(anchoTab3 * 0.1 - ancho_boton/2)
        pos_y = int(altoTab3 * 0.4 - alto_boton/2)
        self.BtnResValores.setGeometry(pos_x, pos_y, ancho_boton*2, alto_boton)
        

        pos_x = int(anchoTab3 * 0.7 - ancho_boton/2)
        pos_y = int(altoTab3 * 0.2 - alto_boton/2)
        self.BtnRutinaPierna.setGeometry(pos_x, pos_y, ancho_boton, alto_boton)
        self.BtnRutinaPierna.setIconSize(self.BtnRutinaPierna.size())

        pos_x = int(anchoTab3 * 0.7 - ancho_boton/2)
        pos_y = int(altoTab3 * 0.32 - alto_boton/2)
        self.BtnRutinaBrazo.setGeometry(pos_x, pos_y, ancho_boton, alto_boton)
        self.BtnRutinaBrazo.setIconSize(self.BtnRutinaBrazo.size())

        pos_x = int(anchoTab3 * 0.7 - ancho_boton/2)
        pos_y = int(altoTab3 * 0.44 - alto_boton/2)
        self.BtnRutinaCaminador.setGeometry(pos_x, pos_y, ancho_boton, alto_boton)
        self.BtnRutinaCaminador.setIconSize(self.BtnRutinaCaminador.size())

        pos_x = int(anchoTab3 * 0.7 - ancho_boton/2)
        pos_y = int(altoTab3 * 0.56 - alto_boton/2)
        self.BtnRutinaPiernaSentado.setGeometry(pos_x, pos_y, ancho_boton, alto_boton)
        self.BtnRutinaPiernaSentado.setIconSize(self.BtnRutinaPiernaSentado.size())

        pos_x = int(anchoTab3 * 0.75 - ancho_boton/2)
        pos_y = int(altoTab3 * 0.68 - alto_boton/2)
        self.BtnDetenerRutina.setGeometry(pos_x, pos_y, ancho_boton, alto_boton)
        self.BtnDetenerRutina.setIconSize(self.BtnDetenerRutina.size())
        

        pos_x = int(anchoTab3 * 0.16 - ancho_boton/2)
        pos_y = int(altoTab3 * 0.71 - alto_boton/2)
        self.BtnY0.setGeometry(pos_x, pos_y, ancho_boton, alto_boton)
        self.BtnY0.setIconSize(self.BtnY0.size())

        # Botón B (Izquierdo)
        pos_x = int(anchoTab3 * 0.05 - ancho_boton/2)
        pos_y = int(altoTab3 * 0.83 - alto_boton/2)
        self.BtnX0.setGeometry(pos_x, pos_y, ancho_boton, alto_boton)
        self.BtnX0.setIconSize(self.BtnX0.size())

        # Botón D (Derecho)
        pos_x = int(anchoTab3 * 0.27 - ancho_boton/2)
        pos_y = int(altoTab3 * 0.83 - alto_boton/2)
        self.BtnX1.setGeometry(pos_x, pos_y, ancho_boton, alto_boton)
        self.BtnX1.setIconSize(self.BtnX1.size())

        # Botón E (Inferior)
        pos_x = int(anchoTab3 * 0.16 - ancho_boton/2)
        pos_y = int(altoTab3 * 0.95 - alto_boton/2)
        self.BtnY1.setGeometry(pos_x, pos_y, ancho_boton, alto_boton)
        self.BtnY1.setIconSize(self.BtnY1.size())

        # Botón Z+
        pos_x = int(anchoTab3 * 0.4 - ancho_boton/2)
        pos_y = int(altoTab3 * 0.73 - alto_boton/2)
        self.BtnZ0.setGeometry(pos_x, pos_y, ancho_boton, alto_boton)
        self.BtnZ0.setIconSize(self.BtnZ0.size())

        # Botón Z-
        pos_x = int(anchoTab3 * 0.4 - ancho_boton/2)
        pos_y = int(altoTab3 * 0.92 - alto_boton/2)
        self.BtnZ1.setGeometry(pos_x, pos_y, ancho_boton, alto_boton)
        self.BtnZ1.setIconSize(self.BtnZ1.size())

        pos_x = int(anchoTab3 * 0.8 - ancho_boton/2)
        pos_y = int(altoTab3 * 0.83 - alto_boton/2)
        self.BtnW.setGeometry(pos_x, pos_y, ancho_boton, alto_boton)
        self.BtnW.setIconSize(self.BtnW.size())

        

        self.BtnY0.setStyleSheet(" font-weight: bold; font-size: 14px;")
        self.BtnX0.setStyleSheet(" font-weight: bold; font-size: 14px;")
        self.BtnX1.setStyleSheet(" font-weight: bold; font-size: 14px;")
        self.BtnY1.setStyleSheet(" font-weight: bold; font-size: 14px;")
        self.BtnZ0.setStyleSheet(" font-weight: bold; font-size: 14px;")
        self.BtnZ1.setStyleSheet(" font-weight: bold; font-size: 14px;")
        self.BtnW.setStyleSheet(" font-weight: bold; font-size: 14px;")



#################################################
    def agregar_pagina4(self):
        
        self.tabDatos.setStyleSheet("background-color: white; color: black;")
        self.imgTab4 = QLabel(self.tabDatos)
        pixmap = QPixmap("imagenes/2sf.png")  # Cambia esto por la ruta de tu imagen
        self.imgTab4.setPixmap(pixmap)

        self.LblNomPaciente = QLabel("Nombre del\nPaciente:", self.tabDatos)
        self.LblNomPaciente.setStyleSheet("font-size: 10px; font-weight: bold; ")

        self.textbox = QLineEdit(self.tabDatos)
        self.textbox.setPlaceholderText("Nombre del paciente")

        self.LblEdad = QLabel("Edad:", self.tabDatos)
        self.LblEdad.setStyleSheet("font-size: 10px; font-weight: bold; ")

        self.textboxEdad = QLineEdit(self.tabDatos)
        self.textboxEdad.setPlaceholderText("Edad del paciente")

        self.LblPadecimeinto = QLabel("Padecimiento:", self.tabDatos)
        self.LblPadecimeinto.setStyleSheet("font-size: 10px; font-weight: bold; ")

        self.textboxPadecimiento = QLineEdit(self.tabDatos)
        self.textboxPadecimiento.setPlaceholderText("Padecimiento del paciente")

        self.LblFecha = QLabel("Fecha de\nconsulta:", self.tabDatos)
        self.LblFecha.setStyleSheet("font-size: 10px; font-weight: bold; ")

        self.EditFecha = QDateEdit(self.tabDatos)
        self.EditFecha.setDate(QDate.currentDate())
        self.EditFecha.setCalendarPopup(True)
        #self.EditFecha.setDate(QDate.currentDate())
        self.EditFecha.setDisplayFormat("dd/MM/yyyy")

        self.Rutinas = QTextEdit(self.tabDatos)
        #self.Rutinas.setFixedSize(QSize(300, 1200))

        self.BtnMostarRutinas = QPushButton("Mostrar", self.tabDatos)
        self.BtnMostarRutinas.clicked.connect(self.mostrar_rutinas)

        self.BtnImprimir = QPushButton("Imprimir", self.tabDatos)
        self.BtnImprimir.clicked.connect(self.imprimir_rutinas)
        

        self.BtnGuardar = QPushButton("Guardar", self.tabDatos)
        self.BtnGuardar.clicked.connect(self.guardar_datos)

        

        self.ajustarComponentesTab4()

    def imprimir_rutinas(self):
        carpeta = "pacientes"
        if not os.path.exists(carpeta):
            QMessageBox.warning(self, "Advertencia", "La carpeta 'pacientes' no existe.")
            return

        archivo, _ = QFileDialog.getOpenFileName(self, "Selecciona archivo para imprimir", carpeta, "Archivos de texto (*.txt)")
        if archivo:
            try:
                if sys.platform.startswith('win'):
                    os.startfile(archivo)
                elif sys.platform.startswith('darwin'):
                    subprocess.Popen(['open', archivo])
                else:
                    subprocess.Popen(['xdg-open', archivo])
            except Exception as e:
                QMessageBox.critical(self, "Error", f"No se pudo abrir el archivo:\n{e}")
        


    def mostrar_rutinas(self):
            carpeta = "pacientes"
            if not os.path.exists(carpeta):
                QMessageBox.warning(self, "Advertencia", "La carpeta 'pacientes' no existe.")
                return

            archivo, _ = QFileDialog.getOpenFileName(self, "Selecciona archivo de rutinas", carpeta, "Archivos de texto (*.txt)")
            if archivo:
                try:
                    with open(archivo, "r", encoding="utf-8") as f:
                        contenido = f.read()
                    self.Rutinas.setPlainText(contenido)
                except Exception as e:
                    QMessageBox.critical(self, "Error", f"No se pudo abrir el archivo:\n{e}")


    def guardar_datos(self):
            nombre = self.textbox.text().strip()
            edad = self.textboxEdad.text().strip()
            padecimiento = self.textboxPadecimiento.text().strip()
            fecha = self.EditFecha.date().toString("dd-MM-yyyy")
            rutinas = self.Rutinas.toPlainText().strip()

            if not nombre:
                QMessageBox.warning(self, "Advertencia", "El nombre del paciente no puede estar vacío.")
                return

            carpeta = "pacientes"
            if not os.path.exists(carpeta):
                os.makedirs(carpeta)

            nombre_archivo = f"{nombre}_{fecha}.txt"
            ruta_archivo = os.path.join(carpeta, nombre_archivo)

            try:
                with open(ruta_archivo, "w", encoding="utf-8") as f:
                    f.write(f"Nombre: {nombre}\n")
                    f.write(f"Edad: {edad}\n")
                    f.write(f"Padecimiento: {padecimiento}\n")
                    f.write(f"Fecha: {fecha}\n")
                    f.write(f"Rutinas:\n{rutinas}\n")
                QMessageBox.information(self, "Guardado", f"Datos guardados en:\n{ruta_archivo}")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"No se pudo guardar el archivo:\n{e}")
        #self.textbox_button.clicked.connect(self.send_custom_text)



    def ajustarComponentesTab4(self):
        #imagen de fondo
        anchoTab4 = self.tabDatos.width()
        altoTab4 = self.tabDatos.height()

        ancho_img = int(anchoTab4 * 0.2) #tamaño del boton en x con base en el ancho del tab
        alto_img = int(altoTab4 * 0.2)

        pos_x = int(anchoTab4 * 0.5 - ancho_img/2)
        pos_y = int(altoTab4 * 0.1 - alto_img/2)
        self.imgTab4.setGeometry(pos_x, pos_y, ancho_img, alto_img)
        self.imgTab4.setScaledContents(True)
        
        anchoCaja = int(anchoTab4 * 0.35) #tamaño del boton en x con base en el ancho del tab
        altoCaja = int(altoTab4 * 0.4) #tamaño del boton en y con base en el alto del tab

        pos_x = int(anchoTab4 * 0.8 - anchoCaja/2)
        pos_y = int(altoTab4 * 0.35 - altoCaja/2)
        self.Rutinas.setGeometry(pos_x, pos_y, anchoCaja, altoCaja)
        self.Rutinas.setPlaceholderText("Rutinas asignadas al paciente")

        # Tamaño de los Componentes
        anchoComponente = int(anchoTab4 * 0.1) #tamaño del boton en x con base en el ancho del tab
        altoComponente = int(altoTab4 * 0.05) #tamaño del boton en y con base en el alto del tab

        anchoTextBox = int(anchoTab4 * 0.2) #tamaño del boton en x con base en el ancho del tab
        altoTextBox = int(altoTab4 * 0.1) #tamaño del boton en y con base en el alto del tab

        pos_x = int(anchoTab4 * 0.1 - anchoComponente/2)
        pos_y = int(altoTab4 * 0.2 - altoComponente/2)
        self.LblNomPaciente.setGeometry(pos_x, pos_y, anchoComponente, altoComponente)

        pos_x = int(anchoTab4 * 0.25 - anchoTextBox/2)
        pos_y = int(altoTab4 * 0.2 - altoTextBox/2)
        self.textbox.setGeometry(pos_x,pos_y ,anchoTextBox, altoTextBox)

        pos_x = int(anchoTab4 * 0.1 - anchoComponente/2)
        pos_y = int(altoTab4 * 0.3 - altoComponente/2)
        self.LblEdad.setGeometry(pos_x, pos_y, anchoComponente, altoComponente)

        pos_x = int(anchoTab4 * 0.25 - anchoTextBox/2)
        pos_y = int(altoTab4 * 0.3 - altoTextBox/2)
        self.textboxEdad.setGeometry(pos_x, pos_y, anchoTextBox, altoTextBox)

        pos_x = int(anchoTab4 * 0.1 - anchoComponente/2)
        pos_y = int(altoTab4 * 0.4 - altoComponente/2)
        self.LblPadecimeinto.setGeometry(pos_x, pos_y, anchoComponente, altoComponente)

        pos_x = int(anchoTab4 * 0.25 - anchoTextBox/2)
        pos_y = int(altoTab4 * 0.4 - altoTextBox/2)
        self.textboxPadecimiento.setGeometry(pos_x, pos_y, anchoTextBox, altoTextBox)

        pos_x = int(anchoTab4 * 0.1 - anchoComponente/2)
        pos_y = int(altoTab4 * 0.5 - altoComponente/2)
        self.LblFecha.setGeometry(pos_x, pos_y, anchoComponente, altoComponente)

        pos_x = int(anchoTab4 * 0.25 - anchoTextBox/2)
        pos_y = int(altoTab4 * 0.5 - altoTextBox/2)
        self.EditFecha.setGeometry(pos_x, pos_y, anchoTextBox, altoTextBox)

        pos_x = int(anchoTab4 * 0.5 - anchoComponente/2)
        pos_y = int(altoTab4 * 0.9 - altoComponente/2)
        self.BtnGuardar.setGeometry(pos_x, pos_y, anchoComponente, altoComponente)

        pos_x = int(anchoTab4 * 0.8 - anchoComponente/2)
        pos_y = int(altoTab4 * 0.1 - altoComponente/2)
        self.BtnMostarRutinas.setGeometry(pos_x, pos_y, anchoComponente, altoComponente)

        pos_x = int(anchoTab4 * 0.8 - anchoComponente/2)
        pos_y = int(altoTab4 * 0.6 - altoComponente/2)
        self.BtnImprimir.setGeometry(pos_x, pos_y, anchoComponente, altoComponente)

    def agregar_pagina5(self):

        self.label_imagen = QLabel(self.tabAjustes)
        pixmap = QPixmap("imagenes/2sf.png")  # Cambia esto por la ruta de tu imagen
        self.label_imagen.setPixmap(pixmap)
        

        self.checkBox = QCheckBox("modo Oscuro",self.tabAjustes)
        self.checkBox.stateChanged.connect(self.cambiar_modo)
        self.checkBox.setStyleSheet("font-weight: bold; font-size: 15px; ")
    # Llamar a ajustar la posición cuando cambie el tamaño
        #self.tabAjustes.resizeEvent = lambda event: self.ajustarComponentesTab5()
        self.ajustarComponentesTab5()


    def cambiar_modo(self, state):
        if state == Qt.Checked:
            # Modo oscuro
            self.tabAjustes.setStyleSheet("background-color: black; color: white;")
            self.tabConexion.setStyleSheet("background-color: black; color: white;")
            self.tabControl.setStyleSheet("background-color: black; color: white;")
            self.tabDatos.setStyleSheet("background-color: black; color: white;")
            self.tabMultimedia.setStyleSheet("background-color: black; color: white;")
        else:
            # Modo claro
            self.tabAjustes.setStyleSheet("background-color: white; color: black;")
            self.tabConexion.setStyleSheet("background-color: white; color: black;")
            self.tabControl.setStyleSheet("background-color: white; color: black;")
            self.tabDatos.setStyleSheet("background-color: white; color: black;")
            self.tabMultimedia.setStyleSheet("background-color: white; color: black;")
    
    def ajustarComponentesTab5(self):
        
        """Ajusta la posición de la imagen en el Tab 5 al cambiar el tamaño."""


        anchoTab5 = self.tabAjustes.width()
        altoTab5 = self.tabAjustes.height()

        ancho_img = int(anchoTab5 * 0.2) #tamaño del boton en x con base en el ancho del tab
        alto_img = int(altoTab5 * 0.2)

        ancho_check = int(anchoTab5 * 0.2) #tamaño del boton en x con base en el ancho del tab
        alto_check = int(altoTab5 * 0.2)

        pos_x = int(anchoTab5 * 0.5 - ancho_img/2)
        pos_y = int(altoTab5 * 0.1 - alto_img/2)
        self.label_imagen.setGeometry(pos_x, pos_y, ancho_img, alto_img)
        self.label_imagen.setScaledContents(True)


        pos_x = int(anchoTab5 * 0.2 - ancho_img/2)
        pos_y = int(altoTab5 * 0.3 - alto_img/2)
        self.checkBox.setGeometry(pos_x, pos_y, ancho_check, alto_check)

        
        
    
    def centrar_ventana(self):
        qr = self.frameGeometry()
        cp = QDesktopWidget().availableGeometry().center()
        qr.moveCenter(cp)
        self.move(qr.topLeft())
    
    def rep(self):
            QSound.play("sonidos/star.wav")

    

    def agregar_pagina6(self):
        self.tabMultimedia.setStyleSheet("background-color: white; color: black;")
        self.ImgTab6 = QLabel(self.tabMultimedia)
        pixmap = QPixmap("imagenes/2sf.png")  # Cambia esto por la ruta de tu imagen
        self.ImgTab6.setPixmap(pixmap)

        self.BtnVideos= QPushButton("Videos", self.tabMultimedia)
        self.BtnVideos.clicked.connect(lambda: self.abrirAplicacion("RepVideos.py"))  # Enviar 'a' al presionar el botón
        #self.BtnVideos.clicked.connect(self.copiar_cuadro)

        self.BtnMusica= QPushButton("Musica", self.tabMultimedia)
        self.BtnMusica.clicked.connect(lambda: self.abrirAplicacion("RepMusica.py"))

        self.ajustarComponentesTab6()

    def abrirAplicacion(self,NombreAplicacion):
        """Abre una aplicación externa."""
        try:
            subprocess.Popen(["python3", NombreAplicacion])
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudo abrir la aplicación: {e}")


    def ajustarComponentesTab6(self):
        
        """Ajusta la posición de la imagen en el Tab 5 al cambiar el tamaño."""

        anchoTab6 = self.tabMultimedia.width()
        altoTab6 = self.tabMultimedia.height()

        anchoImgTab6 = int(anchoTab6 * 0.2) #tamaño del boton en x con base en el ancho del tab
        altoImgTab6 = int(altoTab6 * 0.2)

        anchoElemento = int(anchoTab6 * 0.1) #tamaño del boton en x con base en el ancho del tab
        altoElemento = int(altoTab6 * 0.1)

        pos_x = int(anchoTab6 * 0.5 - anchoImgTab6/2)
        pos_y = int(altoTab6 * 0.1 - altoImgTab6/2)
        self.ImgTab6.setGeometry(pos_x, pos_y, anchoImgTab6, altoImgTab6)
        self.ImgTab6.setScaledContents(True)

        pos_x = int(anchoTab6 * 0.1 - anchoElemento/2)
        pos_y = int(altoTab6 * 0.3 - altoElemento/2)
        self.BtnVideos.setGeometry(pos_x, pos_y,anchoElemento, altoElemento)

        pos_x = int(anchoTab6 * 0.1 - anchoElemento/2)
        pos_y = int(altoTab6 * 0.45 - altoElemento/2)
        self.BtnMusica.setGeometry(pos_x, pos_y,anchoElemento, altoElemento)



if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana_portada = VentanaPortada()
    ventana_portada.show()
    sys.exit(app.exec_())
