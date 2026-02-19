import requests

from PyQt6.QtWidgets import QMainWindow
from PyQt6.QtGui import QPixmap, QImage
from PyQt6.QtCore import QByteArray, Qt

from ui.startprog import Ui_MainWindow

map_api_server = 'https://static-maps.yandex.ru/v1'
geocode_api_server = 'http://geocode-maps.yandex.ru/1.x/'

map_apikey = 'f3a0fe3a-b07e-4840-a1da-06f18b2ddf13'
geocode_apikey = '8013b162-6b42-4997-9691-77b7074026e0'


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.pixmap = None
        self.map_img = None

        self.ll1 = self.ll2 = None
        self.spn1 = self.spn2 = None
        self.pt = ''
        self.current_address = ''

        self.ll2 = 53.902284
        self.ll1 = 27.561831
        self.spn1 = 0.5
        self.spn2 = 0.5

        self.ll_spinbox1.setValue(self.ll1)
        self.ll_spinbox2.setValue(self.ll2)
        self.spn_spinbox1.setValue(self.spn1)
        self.spn_spinbox2.setValue(self.spn2)

        self.theme = True  # True - light, False - dark

        self.setup_ui()
        self.show_map()

    def setup_ui(self):
        self.search_le.setPlaceholderText('Введите название/адрес объекта')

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
        self.post_code_checkbox.stateChanged.connect(self.show_hide_postcode)

        self.search_btn.clicked.connect(self.search_object)
        self.clear_btn.clicked.connect(self.clear_point)

        self.map_lbl.setScaledContents(True)

        self.setStyleSheet("""
                            QMainWindow {
                                background-color: #f5f5f5;
                            }
                            QLabel {
                                color: #333333;
                            }
                            QPushButton {
                                background-color: #ffffff;
                                color: #333333;
                                border: 1px solid #e0e0e0;
                                border-radius: 6px;
                                padding: 8px 16px;
                                font-size: 13px;
                                font-weight: 500;
                            }
                            QPushButton:hover {
                                background-color: #f5f5f5;
                                border-color: #3498db;
                            }
                            QPushButton:pressed {
                                background-color: #e8e8e8;
                            }
                            QPushButton:checked {
                                background-color: #e3f2fd;
                                border-color: #2196f3;
                                color: #1976d2;
                            }
                            QLineEdit {
                                background-color: #ffffff;
                                color: #333333;
                                border: 1px solid #e0e0e0;
                                border-radius: 6px;
                                padding: 6px 10px;
                                font-size: 13px;
                                selection-background-color: #3498db;
                                selection-color: white;
                                min-height: 20px;
                            }
                            QLineEdit:hover {
                                border-color: #3498db;
                                background-color: #fafafa;
                            }
                            QLineEdit:focus {
                                border: 2px solid #3498db;
                                background-color: #ffffff;
                                padding: 5px 9px; 
                            }
                            QLineEdit:placeholder {
                                color: #999999;
                                font-style: italic;
                            }
                            QTextBrowser {
                                background-color: #ffffff;
                                color: #333333;
                                border: 1px solid #e0e0e0;
                                border-radius: 6px;
                                padding: 6px 10px;
                                font-size: 13px;
                                selection-color: white;
                                min-height: 20px;
                            }
                            QDoubleSpinBox {
                                background-color: #ffffff;
                                color: #333333;
                                border: 1px solid #e0e0e0;
                                border-radius: 4px;
                                padding: 4px;
                                font-size: 13px;
                            }
                            QDoubleSpinBox:hover {
                                border-color: #3498db;
                            }
                            QDoubleSpinBox:focus {
                                border: 2px solid #3498db;
                                padding: 3px;
                            }
                            QCheckBox {
                                color: #333333;
                            }
                            QCheckBox::indicator {
                                width: 18px;
                                height: 18px;
                                border: 1px solid #e0e0e0;
                                border-radius: 3px;
                                background-color: #ffffff;
                            }
                            QCheckBox::indicator:checked {
                                background-color: #3498db;
                                border-color: #3498db;
                            }
                        """)

    def search_object(self):
        geocode = self.search_le.text()
        params = {
            'apikey': geocode_apikey,
            'geocode': geocode,
            'format': 'json'
        }
        response = requests.get(geocode_api_server, params=params)
        if not response:
            self.statusbar.showMessage('Не найдено.')
            print('Не найдено')
            return

        self.statusbar.showMessage('')
        response_json = response.json()

        toponym = response_json['response']['GeoObjectCollection']['featureMember'][0]['GeoObject']
        cords = toponym['Point']['pos']
        self.ll_spinbox1.setValue(float(cords.split()[0]))
        self.ll1 = self.ll_spinbox1.value()
        self.ll_spinbox2.setValue(float(cords.split()[1]))
        self.ll2 = self.ll_spinbox2.value()

        try:
            self.current_address = toponym['metaDataProperty']['GeocoderMetaData']['Address']
            self.print_address(self.current_address)
        except Exception as e:
            print(e)

        from scripts.utils import get_spn
        lowerCorner = list(map(float, toponym['boundedBy']['Envelope']['lowerCorner'].split()))
        upperCorner = list(map(float, toponym['boundedBy']['Envelope']['upperCorner'].split()))

        spn = get_spn(
            ' '.join(map(str, lowerCorner)),
            ' '.join(map(str, upperCorner)))

        self.spn_spinbox1.setValue(spn[0])
        self.spn_spinbox2.setValue(spn[1])

        self.pt = f'{self.ll1},{self.ll2},pm2rdm'

        self.show_map()

    def show_map(self):
        params = {
            'apikey': map_apikey,
            'll': f'{self.ll1},{self.ll2}',
            'spn': f'{self.spn1},{self.spn2}',
            'pt': self.pt,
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

        self.change_address()

    def get_ll(self):
        self.ll1, self.ll2 = self.ll_spinbox1.value(), self.ll_spinbox2.value()

        self.show_map()

    def get_spn(self):
        self.spn1, self.spn2 = self.spn_spinbox1.value(), self.spn_spinbox2.value()

        self.show_map()

    def clear_point(self):
        self.pt = ''
        self.current_address = ''

        self.show_map()
        self.print_address('')

    def change_theme(self):
        self.theme = not self.theme
        self.show_map()
        self.change_address()

        if self.theme:
            self.setStyleSheet("""
                    QMainWindow {
                        background-color: #f5f5f5;
                    }
                    QLabel {
                        color: #333333;
                    }
                    QPushButton {
                        background-color: #ffffff;
                        color: #333333;
                        border: 1px solid #e0e0e0;
                        border-radius: 6px;
                        padding: 8px 16px;
                        font-size: 13px;
                        font-weight: 500;
                    }
                    QPushButton:hover {
                        background-color: #f5f5f5;
                        border-color: #3498db;
                    }
                    QPushButton:pressed {
                        background-color: #e8e8e8;
                    }
                    QPushButton:checked {
                        background-color: #e3f2fd;
                        border-color: #2196f3;
                        color: #1976d2;
                    }
                    QLineEdit {
                        background-color: #ffffff;
                        color: #333333;
                        border: 1px solid #e0e0e0;
                        border-radius: 6px;
                        padding: 6px 10px;
                        font-size: 13px;
                        selection-background-color: #3498db;
                        selection-color: white;
                        min-height: 20px;
                    }
                    QLineEdit:hover {
                        border-color: #3498db;
                        background-color: #fafafa;
                    }
                    QLineEdit:focus {
                        border: 2px solid #3498db;
                        background-color: #ffffff;
                        padding: 5px 9px; 
                    }
                    QLineEdit:placeholder {
                        color: #999999;
                        font-style: italic;
                    }
                    QTextBrowser {
                        background-color: #ffffff;
                        color: #333333;
                        border: 1px solid #e0e0e0;
                        border-radius: 6px;
                        padding: 6px 10px;
                        font-size: 13px;
                        selection-color: white;
                        min-height: 20px;
                    }
                    QDoubleSpinBox {
                        background-color: #ffffff;
                        color: #333333;
                        border: 1px solid #e0e0e0;
                        border-radius: 4px;
                        padding: 4px;
                        font-size: 13px;
                    }
                    QDoubleSpinBox:hover {
                        border-color: #3498db;
                    }
                    QDoubleSpinBox:focus {
                        border: 2px solid #3498db;
                        padding: 3px;
                    }
                    QCheckBox {
                        color: #333333;
                    }
                    QCheckBox::indicator {
                        width: 18px;
                        height: 18px;
                        border: 1px solid #e0e0e0;
                        border-radius: 3px;
                        background-color: #ffffff;
                    }
                    QCheckBox::indicator:checked {
                        background-color: #3498db;
                        border-color: #3498db;
                    }
                """)
        else:
            self.setStyleSheet("""
                    QMainWindow {
                        background-color: #2b2b2b;
                    }
                    QLabel {
                        color: #ffffff;
                    }
                    QPushButton {
                        background-color: #2d2d2d;
                        color: #e0e0e0;
                        border: 1px solid #404040;
                        border-radius: 6px;
                        padding: 8px 16px;
                        font-size: 13px;
                        font-weight: 500;
                    }
                    QPushButton:hover {
                        background-color: #3d3d3d;
                        border-color: #64b5f6;
                    }
                    QPushButton:pressed {
                        background-color: #4a4a4a;
                    }
                    QPushButton:checked {
                        background-color: #1e3a5f;
                        border-color: #64b5f6;
                        color: #90caf9;
                    }
                    QLineEdit {
                        background-color: #2d2d2d;
                        color: #e0e0e0;
                        border: 1px solid #404040;
                        border-radius: 6px;
                        padding: 6px 10px;
                        font-size: 13px;
                        selection-background-color: #64b5f6;
                        selection-color: #1a1a1a;
                        min-height: 20px;
                    }
                    QLineEdit:hover {
                        border-color: #64b5f6;
                        background-color: #3d3d3d;
                    }
                    QLineEdit:focus {
                        border: 2px solid #64b5f6;
                        background-color: #2d2d2d;
                        padding: 5px 9px; 
                    }
                    QLineEdit:placeholder {
                        color: #808080;
                        font-style: italic;
                    }
                    QTextBrowser {
                        background-color: #2d2d2d;
                        color: #e0e0e0;
                        border: 1px solid #404040;
                        border-radius: 6px;
                        padding: 6px 10px;
                        font-size: 13px;
                        selection-color: #1a1a1a;
                        min-height: 20px;
                    }
                    QDoubleSpinBox {
                        background-color: #2d2d2d;
                        color: #e0e0e0;
                        border: 1px solid #404040;
                        border-radius: 4px;
                        padding: 4px;
                        font-size: 13px;
                    }
                    QDoubleSpinBox:hover {
                        border-color: #64b5f6;
                    }
                    QDoubleSpinBox:focus {
                        border: 2px solid #64b5f6;
                        padding: 3px;
                    }
                    QCheckBox {
                        color: #ffffff;
                    }
                    QCheckBox::indicator {
                        width: 18px;
                        height: 18px;
                        border: 1px solid #404040;
                        border-radius: 3px;
                        background-color: #2d2d2d;
                    }
                    QCheckBox::indicator:checked {
                        background-color: #64b5f6;
                        border-color: #64b5f6;
                    }
                """)

    def keyPressEvent(self, a0):
        key = a0.key()

        MOVE_FACTOR_LON = 0.2  # для долготы
        MOVE_FACTOR_LAT = 0.15  # для широты

        if key == Qt.Key.Key_PageUp:
            self.zoom_map(0.5)

        elif key == Qt.Key.Key_PageDown:
            self.zoom_map(2.0)

        elif key == Qt.Key.Key_Up:
            delta = self.spn_spinbox2.value() * MOVE_FACTOR_LAT
            new_value = self.ll_spinbox2.value() + delta
            if new_value <= self.ll_spinbox2.maximum():
                self.ll_spinbox2.setValue(new_value)
            else:
                self.ll_spinbox2.setValue(self.ll_spinbox2.maximum())

        elif key == Qt.Key.Key_Down:
            delta = self.spn_spinbox2.value() * MOVE_FACTOR_LAT
            new_value = self.ll_spinbox2.value() - delta
            if new_value >= self.ll_spinbox2.minimum():
                self.ll_spinbox2.setValue(new_value)
            else:
                self.ll_spinbox2.setValue(self.ll_spinbox2.minimum())

        elif key == Qt.Key.Key_Left:
            delta = self.spn_spinbox1.value() * MOVE_FACTOR_LON
            new_value = self.ll_spinbox1.value() - delta
            if new_value >= self.ll_spinbox1.minimum():
                self.ll_spinbox1.setValue(new_value)
            else:
                self.ll_spinbox1.setValue(self.ll_spinbox1.minimum())

        elif key == Qt.Key.Key_Right:
            delta = self.spn_spinbox1.value() * MOVE_FACTOR_LON
            new_value = self.ll_spinbox1.value() + delta
            if new_value <= self.ll_spinbox1.maximum():
                self.ll_spinbox1.setValue(new_value)
            else:
                self.ll_spinbox1.setValue(self.ll_spinbox1.maximum())

    def zoom_map(self, factor):
        new_spn1 = self.spn_spinbox1.value() * factor
        new_spn2 = self.spn_spinbox2.value() * factor

        new_spn1 = max(self.spn_spinbox1.minimum(), min(new_spn1, self.spn_spinbox1.maximum()))
        new_spn2 = max(self.spn_spinbox2.minimum(), min(new_spn2, self.spn_spinbox2.maximum()))

        self.spn_spinbox1.setValue(new_spn1)
        self.spn_spinbox2.setValue(new_spn2)

    def print_address(self, address):
        if not address:
            self.address_text.setText('')
            return

        formatted = address['formatted']

        try:
            if self.post_code_checkbox.isChecked():
                post_code = address['postal_code']
            else:
                post_code = None
        except KeyError:
            post_code = None

        html_text = f'''
        <div style="border: 2px solid blue; border-radius: 10px; padding: 15px;">
            <h2 style="border-bottom: 2px solid blue;">Найденный объект</h2>

            <div>
                <span><b>Полный адрес:</b></span><br>
                <span style="font-size: 18px;">{formatted}</span>
            </div>
            
            {('', f''''< div >
        < span > < b > Почтовый индекс:</b></span><br>
                <span style="font-size: 18px;">{post_code}</span>
            </div>''')[bool(post_code)]}

            <div style="border-top: 1px dashed gray;"></div>
        </div>
        '''

        self.address_text.setText(html_text)

    def show_hide_postcode(self, event):
        self.change_address()

    def change_address(self):
        try:
            geocode = f'{self.ll1},{self.ll2}'
            params = {
                'apikey': geocode_apikey,
                'geocode': geocode,
                'format': 'json'
            }
            response = requests.get(geocode_api_server, params=params)

            if not response:
                return

            response_json = response.json()
            feature_member = response_json['response']['GeoObjectCollection']['featureMember']

            if not feature_member:
                return

            toponym = feature_member[0]['GeoObject']

            if 'metaDataProperty' in toponym and 'GeocoderMetaData' in toponym['metaDataProperty']:
                address = toponym['metaDataProperty']['GeocoderMetaData']['Address']
                self.print_address(address)

        except Exception as e:
            print(e)
            import traceback
            traceback.print_exc()
