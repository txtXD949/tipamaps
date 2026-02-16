import requests

from PyQt6.QtWidgets import QMainWindow
from PyQt6.QtGui import QPixmap, QImage
from PyQt6.QtCore import QByteArray, Qt

from ui.startprog import Ui_MainWindow

map_api_server = 'https://static-maps.yandex.ru/v1'

map_apikey = 'f3a0fe3a-b07e-4840-a1da-06f18b2ddf13'


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.pixmap = None
        self.map_img = None

        self.ll1 = self.ll2 = None
        self.spn1 = self.spn2 = None

        self.ll2 = 53.902284
        self.ll1 = 27.561831
        self.spn1 = 0.002
        self.spn2 = 0.002

        self.ll_spinbox1.setValue(self.ll1)
        self.ll_spinbox2.setValue(self.ll2)
        self.spn_spinbox1.setValue(self.spn1)
        self.spn_spinbox2.setValue(self.spn2)

        self.theme = True  # True - light, False - dark

        self.setup_ui()
        self.show_map()

    def setup_ui(self):
        self.ll_spinbox1.valueChanged.connect(self.get_ll)
        self.ll_spinbox2.valueChanged.connect(self.get_ll)
        self.ll_spinbox1.setRange(-180, 180)
        self.ll_spinbox2.setRange(-90, 90)

        self.spn_spinbox1.valueChanged.connect(self.get_spn)
        self.spn_spinbox2.valueChanged.connect(self.get_spn)
        self.spn_spinbox1.setRange(0.001, 90.0)
        self.spn_spinbox2.setRange(0.001, 90.0)

        self.ll_spinbox1.setSingleStep(0.01)
        self.ll_spinbox2.setSingleStep(0.01)
        self.spn_spinbox1.setSingleStep(0.001)
        self.spn_spinbox2.setSingleStep(0.001)

        self.ll_spinbox1.setDecimals(6)
        self.ll_spinbox2.setDecimals(6)
        self.spn_spinbox1.setDecimals(6)
        self.spn_spinbox2.setDecimals(6)

        self.checkBox.stateChanged.connect(self.change_theme)

    def show_map(self):
        params = {
            'apikey': map_apikey,
            'll': f'{self.ll1},{self.ll2}',
            'spn': f'{self.spn1},{self.spn2}',
            'theme': ('dark', 'light')[self.theme]
        }
        response = requests.get(map_api_server, params=params)

        if not response:
            print(response.status_code)
            return

        im_data = QByteArray(response.content)
        image = QImage()
        if not image.loadFromData(im_data):
            print('no')

        self.pixmap = QPixmap.fromImage(image)
        self.map_lbl.setPixmap(self.pixmap)

    def get_ll(self):
        self.ll1, self.ll2 = self.ll_spinbox1.value(), self.ll_spinbox2.value()

        self.show_map()

    def get_spn(self):
        self.spn1, self.spn2 = self.spn_spinbox1.value(), self.spn_spinbox2.value()

        self.show_map()

    def change_theme(self):
        self.theme = not self.theme
        self.show_map()

        if not self.theme:
            self.setStyleSheet("""
            QMainWindow {
                background: #000;
            }
            QLabel {
                color: #fff;
            }
            """)
            return
        self.setStyleSheet("""
            QMainWindow {
                background: #fff;
            }
            QLabel {
                color: #000;
            }
        """)

    def keyPressEvent(self, a0):
        key = a0.key()

        if key == Qt.Key.Key_PageUp:
            self.spn_spinbox1.setValue(self.spn_spinbox1.value() - 0.001)
            self.spn_spinbox2.setValue(self.spn_spinbox2.value() - 0.001)

        if key == Qt.Key.Key_PageDown:
            self.spn_spinbox1.setValue(self.spn_spinbox1.value() + 0.001)
            self.spn_spinbox2.setValue(self.spn_spinbox2.value() + 0.001)

        if key == Qt.Key.Key_Up:
            self.ll_spinbox2.setValue(self.ll_spinbox2.value() + 0.001)

        if key == Qt.Key.Key_Down:
            self.ll_spinbox2.setValue(self.ll_spinbox2.value() - 0.001)

        if key == Qt.Key.Key_Left:
            self.ll_spinbox1.setValue(self.ll_spinbox1.value() - 0.001)

        if key == Qt.Key.Key_Right:
            self.ll_spinbox1.setValue(self.ll_spinbox1.value() + 0.001)
