import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QWidget, QFileDialog,
    QLabel, QSlider, QListWidget, QDesktopWidget
)
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtMultimedia import QMediaPlayer, QMediaContent
from PyQt5.QtGui import QPixmap , QIcon, QMovie
from PyQt5.QtCore import QUrl
from PyQt5.QtGui import QPixmap
from mutagen.mp3 import MP3
from mutagen.id3 import ID3

RUTA_ULTIMA_CARPETA = "ultima_carpeta.txt"

class MusicPlayer(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Reproductor de Música Kenartus")
        self.setGeometry(100, 100, 800, 600)
        self.setMinimumSize(700, 450)
        self.setStyleSheet("font-weight: bold; color: white; background-color: transparent;")
        self.setWindowIcon(QIcon("imagenes/2sf.png"))

        self.label_gif = QLabel(self)
        self.label_gif.setGeometry(0, 0, self.width(), self.height())
        self.label_gif.setScaledContents(True)
        self.movie = QMovie("imagenes/IrS.gif")
        self.label_gif.setMovie(self.movie)
        self.movie.start()

        self.imgTab4 = QLabel(self)
        pixmap = QPixmap("2sf.png")  # Cambia esto por la ruta de tu imagen
        self.imgTab4.setPixmap(pixmap)

        self.player = QMediaPlayer()
        self.playlist = []
        self.current_index = 0

        # --- Widgets de la interfaz ---
        self.song_list = QListWidget(self)
        self.song_list.itemDoubleClicked.connect(self.select_song)

        # Widget de metadatos
        #self.meta_widget = QWidget(self)
        #self.meta_image = QLabel(self.meta_widget)
        #self.meta_title = QLabel("Título: ", self.meta_widget)
        #self.meta_artist = QLabel("Artista: ", self.meta_widget)
        #self.meta_album = QLabel("Álbum: ", self.meta_widget)
        #self.meta_genre = QLabel("Género: ", self.meta_widget)
        #self.meta_lyrics = QLabel("Letra: ", self.meta_widget)
        #self.meta_lyrics.setWordWrap(True)

        # Etiqueta de canción actual
        self.song_label = QLabel("No hay canciones cargadas", self)
        self.song_label.setStyleSheet("font-size: 16px; font-weight: bold;")
        self.song_label.setAlignment(Qt.AlignCenter)

        # Etiqueta de tiempo
        self.time_label = QLabel("00:00 / 00:00", self)
        self.time_label.setAlignment(Qt.AlignCenter)
        self.time_label.setStyleSheet("font-size: 14px;")

        # Slider de progreso
        self.progress_slider = QSlider(Qt.Horizontal, self)
        self.progress_slider.setRange(0, 0)
        self.progress_slider.sliderMoved.connect(self.set_position)

        # Botones de control
        self.previous_button = QPushButton("<<", self)
        self.previous_button.setStyleSheet("font-size: 25px")
        self.previous_button.clicked.connect(self.previous_song)

        self.play_pause_button = QPushButton(">II", self)
        self.play_pause_button.setStyleSheet("font-size: 25px")
        self.play_pause_button.clicked.connect(self.play_pause)

        self.next_button = QPushButton(">>", self)
        self.next_button.setStyleSheet("font-size: 25px")
        self.next_button.clicked.connect(self.next_song)

        self.scan_button = QPushButton("|||", self)
        self.scan_button.setStyleSheet("font-size: 10px")
        self.scan_button.setToolTip("Escanear Carpeta")
        self.scan_button.clicked.connect(self.scan_folder)

        # Slider de volumen
        self.volume_slider = QSlider(Qt.Vertical, self)
        self.volume_slider.setRange(0, 100)
        self.volume_slider.setValue(100)
        self.volume_slider.valueChanged.connect(self.adjust_volume)

        self.volume_label = QLabel("Volumen", self)
        self.volume_label.setAlignment(Qt.AlignCenter)

        # --- Conexiones del reproductor ---
        self.player.positionChanged.connect(self.update_position)
        self.player.durationChanged.connect(self.update_duration)
        self.player.mediaStatusChanged.connect(self.check_song_end)

        # Cargar la última carpeta escaneada si existe
        QTimer.singleShot(0, self.centrar_ventana)
        self.cargar_ultima_carpeta()
        self.ajustarComponentes()

    def ajustarComponentes(self):
        alto = self.height()
        ancho = self.width()
        self.label_gif.setGeometry(0, 0,ancho,alto)

        

        ancho_img = int(ancho * 0.2) #tamaño del boton en x con base en el ancho del tab
        alto_img = int(alto * 0.2)

        pos_x = int(ancho * 0.5 - ancho_img/2)
        pos_y = int(alto * 0.13 - alto_img/2)
        self.imgTab4.setGeometry(pos_x, pos_y, ancho_img, alto_img)
        self.imgTab4.setScaledContents(True)

        anchoElemento = int(ancho * 0.1) #tamaño del boton en x con base en el ancho del tab
        altoElemento = int(alto * 0.1)

        # Botón anterior
        pos_x = int(ancho * 0.35 - anchoElemento/2)
        pos_y = int(alto * 0.9 - altoElemento/2)
        self.previous_button.setGeometry(pos_x,pos_y, anchoElemento, altoElemento)

        # Botón play/pausa
        pos_x = int(ancho * 0.5 - anchoElemento/2)
        pos_y = int(alto * 0.9 - altoElemento/2)
        self.play_pause_button.setGeometry(pos_x,pos_y, anchoElemento, altoElemento)

        # Botón siguiente
        pos_x = int(ancho * 0.65 - anchoElemento/2)
        pos_y = int(alto * 0.9 - altoElemento/2)
        self.next_button.setGeometry(pos_x,pos_y, anchoElemento, altoElemento)

        # Botón escanear carpeta
        anchoEscan = int(ancho * 0.05)
        altoEscan = int(alto * 0.05)
        pos_x = int(ancho * 0.9 - anchoEscan/2)
        pos_y = int(alto * 0.1 - altoEscan/2)
        self.scan_button.setGeometry(pos_x, pos_y, anchoEscan, altoEscan)

        # --- Slider de progreso ---
        #slider_w = int(ancho * 0.7)
        #slider_h = int(alto * 0.04)
        #x_slider = int(ancho * 0.15)
        #y_slider = int(alto * 0.6)
        anchoslider = int(ancho * 0.9)
        pos_x = int(ancho * 0.5 - anchoslider/2)
        pos_y = int(alto * 0.8 - altoElemento/2)
        #self.progress_slider.setGeometry(x_slider, y_slider, slider_w, slider_h)
        self.progress_slider.setGeometry(pos_x, pos_y, anchoslider, altoElemento)
        # --- Etiquetas ---
        anchoLabel = int(ancho * 0.8)

        pos_x = int(ancho * 0.5 - anchoLabel/2)
        pos_y = int(alto * 0.7 - altoElemento/2)
        self.song_label.setGeometry(pos_x, pos_y, anchoLabel, altoElemento)
        
        pos_x = int(ancho * 0.5 - anchoLabel/2)
        pos_y = int(alto * 0.77 - altoElemento/2)
        self.time_label.setGeometry(pos_x, pos_y, anchoLabel, altoElemento)

        # --- Slider de volumen ---
        altoSlider = int(alto * 0.2)
        pos_x = int(ancho * 0.9 - anchoElemento/2)
        pos_y = int(alto * 0.5 - altoSlider/2)
        self.volume_slider.setGeometry(pos_x, pos_y, anchoElemento, altoSlider)
        
        pos_x = int(ancho * 0.9 - anchoLabel/2)
        pos_y = int(alto * 0.35 - altoElemento/2)
        self.volume_label.setGeometry(pos_x, pos_y, anchoLabel, altoElemento)

        # --- Lista de canciones ---
        anchoCaja = int(ancho * 0.7)
        altoCaja = int(alto * 0.4)

        pos_x = int(ancho * 0.5 - anchoCaja/2)
        pos_y = int(alto * 0.45 - altoCaja/2)
        self.song_list.setGeometry(pos_x, pos_y, anchoCaja, altoCaja)

        # --- Metadatos ---
        

        #meta_x = int(ancho * 0.1)
        #meta_y = int(alto * 0.1)
        #meta_w = int(ancho * 0.5)
        #meta_h = int(alto * 0.9)
        #self.meta_widget.setGeometry(meta_x, meta_y, meta_w, meta_h)
        ##self.meta_image.setGeometry(int(meta_w * 0.05), int(meta_h * 0.05), int(meta_w * 0.3), int(meta_h * 0.4))
        #y_meta = int(meta_h * 0.5)
        #self.meta_title.setGeometry(int(meta_w*0.00), y_meta, int(meta_w * 0.55), 25)
        #self.meta_artist.setGeometry(int(meta_w * 0.00), y_meta + 25, int(meta_w * 0.55), 25)
        #self.meta_album.setGeometry(int(meta_w * 0.00), y_meta + 50, int(meta_w * 0.55), 25)
        #self.meta_genre.setGeometry(int(meta_w * 0.00), y_meta + 75, int(meta_w * 0.55), 25)
        #self.meta_lyrics.setGeometry(int(meta_w * 0.00), y_meta + 100, int(meta_w * 0.55), 25)


    def resizeEvent(self, event):
        self.ajustarComponentes()
        super().resizeEvent(event)

    def centrar_ventana(self):
        qr = self.frameGeometry()
        cp = QDesktopWidget().availableGeometry().center()
        qr.moveCenter(cp)
        self.move(qr.topLeft())

    # --- Funciones de control ---
    def scan_folder(self):
        folder = QFileDialog.getExistingDirectory(self, "Seleccionar Carpeta")
        if folder:
            with open(RUTA_ULTIMA_CARPETA, "w", encoding="utf-8") as f:
                f.write(folder)
            self.cargar_canciones_de_carpeta(folder)

    def cargar_ultima_carpeta(self):
        if os.path.exists(RUTA_ULTIMA_CARPETA):
            with open(RUTA_ULTIMA_CARPETA, "r", encoding="utf-8") as f:
                carpeta = f.read().strip()
            if carpeta and os.path.isdir(carpeta):
                self.cargar_canciones_de_carpeta(carpeta)

    def cargar_canciones_de_carpeta(self, folder):
        self.playlist = [os.path.join(folder, f) for f in os.listdir(folder) if f.endswith(".mp3")]
        self.song_list.clear()
        for song in self.playlist:
            self.song_list.addItem(os.path.basename(song))
        if self.playlist:
            self.current_index = 0
            self.play_song()
        else:
            self.song_label.setText("No se encontraron canciones en la carpeta")
            self.limpiar_metadatos()

    def select_song(self, item):
        index = self.song_list.row(item)
        self.current_index = index
        self.play_song()

    def play_song(self):
        song_path = self.playlist[self.current_index]
        self.player.setMedia(QMediaContent(QUrl.fromLocalFile(song_path)))
        self.song_label.setText(f"Reproduciendo: {os.path.basename(song_path)}")
        self.player.play()
        self.song_list.setCurrentRow(self.current_index)
        #self.mostrar_metadatos(song_path)

    def play_pause(self):
        if self.player.state() == QMediaPlayer.PlayingState:
            self.player.pause()
        else:
            self.player.play()

    def next_song(self):
        if self.playlist:
            self.current_index = (self.current_index + 1) % len(self.playlist)
            self.play_song()

    def previous_song(self):
        if self.playlist:
            self.current_index = (self.current_index - 1) % len(self.playlist)
            self.play_song()

    def adjust_volume(self, value):
        self.player.setVolume(value)

    def update_position(self, position):
        self.progress_slider.setValue(position)
        duracion = self.player.duration()
        transcurrido = self.formato_tiempo(position // 1000)
        restante = self.formato_tiempo((duracion - position) // 1000) if duracion > 0 else "00:00"
        self.time_label.setText(f"{transcurrido} / {restante}")

    def update_duration(self, duration):
        self.progress_slider.setRange(0, duration)

    def set_position(self, position):
        self.player.setPosition(position)

    def check_song_end(self, status):
        if status == QMediaPlayer.EndOfMedia:
            self.next_song()

    #def mostrar_metadatos(self, song_path):
    #    try:
    #        audio = MP3(song_path, ID3=ID3)
    #        tags = audio.tags
    #        self.meta_title.setText("Título: " + (tags.get('TIT2').text[0] if tags.get('TIT2') else ""))
    #        self.meta_artist.setText("Artista: " + (tags.get('TPE1').text[0] if tags.get('TPE1') else ""))
    #        self.meta_album.setText("Álbum: " + (tags.get('TALB').text[0] if tags.get('TALB') else ""))
    #        self.meta_genre.setText("Género: " + (tags.get('TCON').text[0] if tags.get('TCON') else ""))
    #        # Imagen
    #        if tags.get('APIC:'):
    #            img_data = tags.get('APIC:').data
    #            pixmap = QPixmap()
    #            pixmap.loadFromData(img_data)
    #            self.meta_image.setPixmap(pixmap)
    #        else:
    #            self.meta_image.setPixmap(QPixmap())
    #        # Letra
    #        if tags.get('USLT::eng'):
    #            self.meta_lyrics.setText("Letra:\n" + tags.get('USLT::eng').text)
    #        else:
    #            self.meta_lyrics.setText("Letra: No disponible")
    #    except Exception:
    #        self.limpiar_metadatos()

    #def limpiar_metadatos(self):
    #    self.meta_title.setText("Título: ")
    #    self.meta_artist.setText("Artista: ")
    #    self.meta_album.setText("Álbum: ")
    #    self.meta_genre.setText("Género: ")
    #    self.meta_image.setPixmap(QPixmap())
    #    self.meta_lyrics.setText("Letra: No disponible")

    def formato_tiempo(self, segundos):
        min, sec = divmod(segundos, 60)
        return f"{int(min):02d}:{int(sec):02d}"

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MusicPlayer()
    window.show()
    sys.exit(app.exec_())
