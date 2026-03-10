import sys
import os
import json
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QVBoxLayout, QHBoxLayout, QWidget,
    QFileDialog, QLabel, QListWidget, QSlider)
from PyQt5.QtMultimedia import QMediaPlayer, QMediaContent
from PyQt5.QtGui import QPixmap , QIcon, QMovie
from PyQt5.QtMultimediaWidgets import QVideoWidget
from PyQt5.QtCore import QUrl, Qt

class VideoPlayer(QMainWindow):
    def __init__(self):
        super().__init__()

        # Configuración de la ventana
        self.setWindowTitle("Reproductor de Videos")
        self.setGeometry(100, 100, 800, 600)  # Configuración inicial de tamaño
        self.setStyleSheet("font-weight: bold; color: white; background-color: transparent;")

        #self.label_gif = QLabel(self)
        #self.label_gif.setGeometry(0, 0, self.width(), self.height())
        #self.label_gif.setScaledContents(True)
        #self.movie = QMovie("IrS.gif")
        #self.label_gif.setMovie(self.movie)
        #self.movie.start()

        self.imgTab4 = QLabel(self)
        pixmap = QPixmap("imagenes/2sf.png")  # Cambia esto por la ruta de tu imagen
        self.imgTab4.setPixmap(pixmap)

        # Inicializar el reproductor multimedia
        self.player = QMediaPlayer()
        self.video_widget = QVideoWidget()
        self.player.setVideoOutput(self.video_widget)

        # Estado de pantalla completa
        self.is_fullscreen = False

        # Lista de videos
        self.playlist = []
        self.current_index = 0
        self.last_position = 0  # Posición del video al cerrar el programa

        # Crear botones
        self.play_pause_button = QPushButton("Play/Pause")
        self.play_pause_button.clicked.connect(self.play_pause)

        self.next_button = QPushButton("Siguiente")
        self.next_button.clicked.connect(self.next_video)

        self.previous_button = QPushButton("Anterior")
        self.previous_button.clicked.connect(self.previous_video)

        self.scan_button = QPushButton("Escanear Carpeta")
        self.scan_button.clicked.connect(self.scan_folder)

        # Botón de pantalla completa
        self.fullscreen_button = QPushButton("Pantalla Completa")
        self.fullscreen_button.clicked.connect(self.toggle_fullscreen)

        # Lista lateral para mostrar los videos
        self.video_list = QListWidget()
        self.video_list.itemClicked.connect(self.select_video)

        # Slider para controlar el progreso del video
        self.progress_slider = QSlider(Qt.Horizontal)
        self.progress_slider.setRange(0, 0)
        self.progress_slider.sliderMoved.connect(self.set_position)

        # Actualizar el progreso del video
        self.player.positionChanged.connect(self.update_position)
        self.player.durationChanged.connect(self.update_duration)

        # Etiqueta para mostrar el video actual
        self.video_label = QLabel("No hay videos cargados")
        self.video_label.setStyleSheet("font-size: 16px;")

        # Etiqueta para mostrar el tiempo transcurrido
        self.time_label = QLabel("00:00 / 00:00")
        self.time_label.setAlignment(Qt.AlignCenter)
        self.time_label.setStyleSheet("font-size: 14px;")

        # Crear el diseño
        control_layout = QHBoxLayout()
        control_layout.addWidget(self.previous_button)
        control_layout.addWidget(self.play_pause_button)
        control_layout.addWidget(self.next_button)
        control_layout.addWidget(self.scan_button)

        main_layout = QHBoxLayout()
        video_layout = QVBoxLayout()
        video_layout.addWidget(self.video_widget)
        video_layout.addWidget(self.video_label)
        video_layout.addWidget(self.time_label)
        video_layout.addWidget(self.progress_slider)
        video_layout.addLayout(control_layout)
        video_layout.addWidget(self.fullscreen_button)  # Agregar el botón aquí

        main_layout.addWidget(self.video_list, 1)
        main_layout.addLayout(video_layout, 3)

        # Configurar el contenedor principal
        container = QWidget()
        container.setLayout(main_layout)
        self.setCentralWidget(container)

        # Cargar la lista de videos guardada y la última posición
        self.load_playlist()

        # Mostrar la ventana maximizada (con botones de minimizar, maximizar y cerrar)
        self.showMaximized()

        # Detectar doble clic en el video
        self.video_widget.mouseDoubleClickEvent = self.toggle_fullscreen_on_double_click
        
        self.video_widget.mousePressEvent = self.toggle_play_pause_on_click
        self.ajustarComponentes()

    def ajustarComponentes(self):
        alto = self.height()
        ancho = self.width()
        #self.label_gif.setGeometry(0, 0,ancho,alto)

        ancho_img = int(ancho * 0.2) #tamaño del boton en x con base en el ancho del tab
        alto_img = int(alto * 0.2)

        pos_x = int(ancho * 0.1 - ancho_img/2)
        pos_y = int(alto * 0.8 - alto_img/2)
        self.imgTab4.setGeometry(pos_x, pos_y, ancho_img, alto_img)
        self.imgTab4.setScaledContents(True)

        #ancho_img = int(ancho * 0.2) #tamaño del boton en x con base en el ancho del tab
        #alto_img = int(alto * 0.2)
#
        #pos_x = int(ancho * 0.5 - ancho_img/2)
        #pos_y = int(alto * 0.13 - alto_img/2)
        #self.imgTab4.setGeometry(pos_x, pos_y, ancho_img, alto_img)
        #self.imgTab4.setScaledContents(True)
    
    
    def resizeEvent(self, event):
        self.ajustarComponentes()
        super().resizeEvent(event)

    def play_pause(self):
        if self.player.state() == QMediaPlayer.PlayingState:
            self.player.pause()
        else:
            self.player.play()
    
    def toggle_play_pause_on_click(self, event):
        if event.button() == Qt.LeftButton:
            self.play_pause()

    def next_video(self):
        if self.playlist:
            self.current_index = (self.current_index + 1) % len(self.playlist)
            self.play_video()

    def previous_video(self):
        if self.playlist:
            self.current_index = (self.current_index - 1) % len(self.playlist)
            self.play_video()

    def scan_folder(self):
        folder = QFileDialog.getExistingDirectory(self, "Seleccionar Carpeta")
        if folder:
            self.playlist = [os.path.join(folder, f) for f in os.listdir(folder) if f.endswith((".mp4", ".avi", ".mkv"))]
            self.update_video_list()
            if self.playlist:
                self.current_index = 0
                self.play_video()
            else:
                self.video_label.setText("No se encontraron videos en la carpeta")

    def play_video(self):
        video_path = self.playlist[self.current_index]
        if not os.path.exists(video_path):
            self.video_label.setText(f"Error: No se encontró el archivo {os.path.basename(video_path)}")
            return
        self.player.setMedia(QMediaContent(QUrl.fromLocalFile(video_path)))
        self.video_label.setText(f"Reproduciendo: {os.path.basename(video_path)}")
        self.player.setPosition(self.last_position)  # Retomar desde la última posición
        self.player.play()

    def select_video(self, item):
        self.current_index = self.video_list.row(item)
        self.last_position = 0  # Reiniciar la posición al seleccionar un nuevo video
        self.play_video()

    def update_position(self, position):
        self.progress_slider.setValue(position)
        self.last_position = position  # Guardar la posición actual
        self.update_time_label()

    def update_duration(self, duration):
        self.progress_slider.setRange(0, duration)
        self.update_time_label()

    def set_position(self, position):
        self.player.setPosition(position)

    def update_video_list(self):
        self.video_list.clear()
        for video in self.playlist:
            self.video_list.addItem(os.path.basename(video))
        self.save_playlist()

    def save_playlist(self):
        # Guardar la lista de videos y la última posición en un archivo JSON
        data = {
            "playlist": self.playlist,
            "current_index": self.current_index,
            "last_position": self.last_position
        }
        try:
            with open("playlist.json", "w") as file:
                json.dump(data, file)
        except Exception as e:
            print(f"Error al guardar la lista de reproducción: {e}")

    def load_playlist(self):
        # Cargar la lista de videos y la última posición desde un archivo JSON
        if os.path.exists("playlist.json"):
            try:
                with open("playlist.json", "r") as file:
                    data = json.load(file)
                    self.playlist = data.get("playlist", [])
                    self.current_index = data.get("current_index", 0)
                    self.last_position = data.get("last_position", 0)
            except json.JSONDecodeError:
                print("Error: El archivo playlist.json está corrupto. Se iniciará con una lista vacía.")
                self.playlist = []
                self.current_index = 0
                self.last_position = 0
            except Exception as e:
                print(f"Error al cargar la lista de reproducción: {e}")
        self.update_video_list()

    def update_time_label(self):
        # Actualizar el tiempo transcurrido y la duración total
        position = self.player.position() // 1000  # Convertir a segundos
        duration = self.player.duration() // 1000  # Convertir a segundos
        current_time = f"{position // 60:02}:{position % 60:02}"
        total_time = f"{duration // 60:02}:{duration % 60:02}"
        self.time_label.setText(f"{current_time} / {total_time}")

    def toggle_fullscreen(self):
        if not self.is_fullscreen:
            self.video_widget.setFullScreen(True)
            self.is_fullscreen = True
        else:
            self.video_widget.setFullScreen(False)
            self.is_fullscreen = False

    def toggle_fullscreen_on_double_click(self, event):
        self.toggle_fullscreen()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = VideoPlayer()
    window.show()
    sys.exit(app.exec_())
