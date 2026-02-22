import requests

from geopy.distance import distance
import math

from PyQt6.QtWidgets import QMainWindow
from PyQt6.QtGui import QPixmap, QImage
from PyQt6.QtCore import QByteArray, Qt

from ui.main_widow_ui import Ui_MainWindow

map_api_server = 'https://static-maps.yandex.ru/v1'
geocode_api_server = 'http://geocode-maps.yandex.ru/1.x/'

map_apikey = 'f3a0fe3a-b07e-4840-a1da-06f18b2ddf13'
geocode_apikey = '8013b162-6b42-4997-9691-77b7074026e0'


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        from . import SaveManager
        self.save_manager = SaveManager()
        self.save_manager.open_file()

        self.setupUi(self)

        self.pixmap = None
        self.map_img = None

        self.ll1 = self.ll2 = None
        self.spn1 = self.spn2 = None
        self.pt = ''
        self.current_address = ''

        self.ll2 = self.save_manager.get_data('ll')[1]
        self.ll1 = self.save_manager.get_data('ll')[0]
        self.spn1 = self.save_manager.get_data('spn')[0]
        self.spn2 = self.save_manager.get_data('spn')[1]

        self.ll_spinbox1.setValue(self.ll1)
        self.ll_spinbox2.setValue(self.ll2)
        self.spn_spinbox1.setValue(self.spn1)
        self.spn_spinbox2.setValue(self.spn2)

        self.theme = self.save_manager.get_data('theme')  # True - light, False - dark

        self.setup_ui()
        self.show_map()

    def setup_ui(self):
        self.setWindowTitle('TipaMaps')
        (self.apply_dark_theme, self.apply_light_theme)[self.theme]()

        self.map_lbl.setMouseTracking(True)

        self.ll_spinbox1.valueChanged.connect(self.get_ll)
        self.ll_spinbox2.valueChanged.connect(self.get_ll)

        self.spn_spinbox1.valueChanged.connect(self.get_spn)
        self.spn_spinbox2.valueChanged.connect(self.get_spn)

        if not self.theme:
            self.checkBox.setChecked(True)
        self.checkBox.stateChanged.connect(self.change_theme)

        self.post_code_checkbox.stateChanged.connect(self.show_hide_postcode)

        self.search_btn.clicked.connect(self.search_object)
        self.clear_btn.clicked.connect(self.clear_point)

    def search_object(self):
        geocode = self.search_line.text()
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

    def show_map(self, skip_address=False):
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

        if not skip_address:
            self.change_address()

        self.save_manager.change_data('ll', [self.ll1, self.ll2])
        self.save_manager.change_data('spn', [self.spn1, self.spn2])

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

    def change_theme(self, event):
        self.theme = not self.theme
        self.show_map()
        self.change_address()

        self.toggle_theme(event)

        self.save_manager.change_data('theme', self.theme)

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

    def pixel_to_geo(self, x, y):
        label_width = self.map_lbl.width()
        label_height = self.map_lbl.height()

        pixmap_width = self.pixmap.width()
        pixmap_height = self.pixmap.height()

        # Вычисляем масштаб отображения
        scale_x = pixmap_width / label_width
        scale_y = pixmap_height / label_height
        scale = max(scale_x, scale_y)

        display_width = pixmap_width / scale
        display_height = pixmap_height / scale

        offset_x = (label_width - display_width) / 2
        offset_y = (label_height - display_height) / 2

        if x < offset_x or x > offset_x + display_width or y < offset_y or y > offset_y + display_height:
            return None, None

        img_x = (x - offset_x) * scale
        img_y = (y - offset_y) * scale

        # Смещение от центра в пикселях
        dx = img_x - pixmap_width / 2
        dy = pixmap_height / 2 - img_y

        # Вычисляем масштабный коэффициент из spn
        import math
        zoom = math.log2(360 / self.spn1)

        # Константа
        PIXEL_TO_DEGREE = 0.0000578

        lon = self.ll1 + dx * PIXEL_TO_DEGREE * 2 ** (15 - zoom)

        lat = self.ll2 + dy * PIXEL_TO_DEGREE * math.cos(math.radians(self.ll2)) * 2 ** (15 - zoom)

        # Нормализация
        if lon > 180:
            lon -= 360
        elif lon < -180:
            lon += 360

        return lon, lat

    def find_object_by_click(self, lon, lat):
        if lon is None or lat is None:
            return

        # Точка
        self.pt = f'{lon},{lat},pm2rdm'

        # Запрос
        geocode = f'{lon},{lat}'
        params = {
            'geocode': geocode,
            'apikey': geocode_apikey,
            'format': 'json',
            'results': 1
        }
        response = requests.get(geocode_api_server, params=params)

        if response:
            response_json = response.json()
            fm = response_json['response']['GeoObjectCollection']['featureMember']

            if fm:
                toponym = fm[0]['GeoObject']
                address = toponym['metaDataProperty']['GeocoderMetaData']['Address']
                self.current_address = address
                self.print_address(address)
                self.statusbar.showMessage('')
            else:
                self.statusbar.showMessage('Объект не найден')
        else:
            self.statusbar.showMessage('Ошибка запроса')

        self.search_line.clear()

        self.show_map(skip_address=True)

    def mousePressEvent(self, a0):
        if a0.button() == Qt.MouseButton.LeftButton:
            pos = self.map_lbl.mapFrom(self, a0.pos())

            if 0 <= pos.x() <= self.map_lbl.width() and 0 <= pos.y() <= self.map_lbl.height():
                lon, lat = self.pixel_to_geo(pos.x(), pos.y())

                if lon is not None and lat is not None:
                    self.find_object_by_click(lon, lat)
                    return

        super().mousePressEvent(a0)
