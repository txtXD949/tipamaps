import requests
import math

from PyQt6.QtWidgets import QMainWindow
from PyQt6.QtGui import QPixmap, QImage, QIcon
from PyQt6.QtCore import QByteArray, Qt
from PyQt6 import QtCore

from ui.main_widow_ui import Ui_MainWindow

map_api_server = 'https://static-maps.yandex.ru/v1'
geocode_api_server = 'http://geocode-maps.yandex.ru/1.x/'
search_api_server = "https://search-maps.yandex.ru/v1/"

map_apikey = 'f3a0fe3a-b07e-4840-a1da-06f18b2ddf13'
geocode_apikey = '8013b162-6b42-4997-9691-77b7074026e0'
search_apikey = "dda3ddba-c9ea-4ead-9010-f43fbc15c6e3"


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
        self.z = self.save_manager.get_data('z')

        self.ll_spinbox1.setValue(self.ll1)
        self.ll_spinbox2.setValue(self.ll2)
        self.spn_spinbox1.setValue(self.spn1)
        self.spn_spinbox2.setValue(self.spn2)

        self.theme = self.save_manager.get_data('theme')  # True - light, False - dark

        self.setup_ui()
        self.show_map()

    def setup_ui(self):
        self.setWindowTitle('TipaMaps')
        self.setWindowIcon(QIcon('./assets/icons/tipamaps.ico'))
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

        # Конвертация spn в z
        max_spn = max(spn[0], spn[1])
        if max_spn > 0:
            raw_z = 13 - math.log2(max_spn * 2)
            self.z = max(1, min(20, int(raw_z)))
        else:
            self.z = 10

        self.pt = f'{self.ll1},{self.ll2},pm2rdm'

        self.spn_spinbox1.setValue(spn[0])
        self.spn_spinbox2.setValue(spn[1])

        self.show_map()

    def search_biz(self, lon, lat):
        try:
            geocode = f'{lon},{lat}'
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

            address = \
                response_json['response']['GeoObjectCollection']['featureMember'][0]['GeoObject']['metaDataProperty'][
                    'GeocoderMetaData']['text']

            params = {
                'apikey': search_apikey,
                'text': address,
                'lang': 'ru_RU',
                'll': f'{lon},{lat}',
                'type': 'biz',
                'results': 10
            }
            response = requests.get(search_api_server, params=params)
            if not response:
                self.statusbar.showMessage('Организаций по близости не найдено')
                return

            json_response = response.json()
            orgs = json_response['features']

            org = None
            min_dist = float('inf')

            for o in orgs:
                point = o["geometry"]["coordinates"]
                dist = self.get_distance((point[0], point[1]), (lon, lat))

                if dist <= 50 and dist < min_dist:
                    org = o
                    min_dist = dist

            if org is None:
                self.statusbar.showMessage('Организаций по близости не найдено')
                return

            org_point = org["geometry"]["coordinates"]

            self.pt = f'{org_point[0]},{org_point[1]},pm2blm'

            self.show_map(skip_address=True)
            self.print_biz_info(org['properties']['CompanyMetaData'])

        except Exception as e:
            print('ss')
            print(e)

    def get_distance(self, c1, c2):
        from haversine import haversine
        return haversine(c1, c2) * 1000

    def show_map(self, skip_address=False):
        params = {
            'apikey': map_apikey,
            'll': f'{self.ll1},{self.ll2}',
            'z': self.z,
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
        self.save_manager.change_data('z', self.z)

    def get_ll(self):
        self.ll1, self.ll2 = self.ll_spinbox1.value(), self.ll_spinbox2.value()

        self.show_map()

    def get_spn(self):
        self.spn1, self.spn2 = self.spn_spinbox1.value(), self.spn_spinbox2.value()
        self.update_z_from_spn()

        self.show_map()

    def clear_point(self):
        self.post_code_checkbox.setEnabled(True)
        self.pt = ''
        self.current_address = ''
        self.show_map()
        self.print_address('')

    def change_theme(self, event):
        self.theme = not self.theme
        self.show_map(skip_address=True)

        self.toggle_theme(event)

        self.save_manager.change_data('theme', self.theme)

    def keyPressEvent(self, a0):
        key = a0.key()

        # Зум
        if key == Qt.Key.Key_PageUp:
            if self.z < 20:
                self.z += 1
                self.spn_spinbox1.blockSignals(True)
                self.spn_spinbox2.blockSignals(True)

                self.spn1 = 180 / (2 ** (self.z - 1))
                self.spn2 = 180 / (2 ** (self.z - 1))
                self.spn_spinbox1.setValue(self.spn1)
                self.spn_spinbox2.setValue(self.spn2)

                self.spn_spinbox1.blockSignals(False)
                self.spn_spinbox2.blockSignals(False)

                self.show_map(skip_address=True)
            return

        elif key == Qt.Key.Key_PageDown:
            if self.z > 1:
                self.z -= 1
                self.spn_spinbox1.blockSignals(True)
                self.spn_spinbox2.blockSignals(True)

                self.spn1 = 180 / (2 ** (self.z - 1))
                self.spn2 = 180 / (2 ** (self.z - 1))
                self.spn_spinbox1.setValue(self.spn1)
                self.spn_spinbox2.setValue(self.spn2)

                self.spn_spinbox1.blockSignals(False)
                self.spn_spinbox2.blockSignals(False)

                self.show_map(skip_address=True)
            return

        # Перемещение
        MOVE_FACTOR = 0.1

        if key == Qt.Key.Key_Up:
            delta = self.spn2 * MOVE_FACTOR
            self.ll_spinbox2.setValue(self.ll_spinbox2.value() + delta)
            self.show_map()

        elif key == Qt.Key.Key_Down:
            delta = self.spn2 * MOVE_FACTOR
            self.ll_spinbox2.setValue(self.ll_spinbox2.value() - delta)
            self.show_map()

        elif key == Qt.Key.Key_Left:
            delta = self.spn1 * MOVE_FACTOR
            new_value = self.ll_spinbox1.value() - delta
            # Границы
            if new_value >= self.ll_spinbox1.minimum():
                self.ll_spinbox1.setValue(new_value)
            self.show_map()

        elif key == Qt.Key.Key_Right:
            delta = self.spn1 * MOVE_FACTOR
            new_value = self.ll_spinbox1.value() + delta
            # Границы
            if new_value <= self.ll_spinbox1.maximum():
                self.ll_spinbox1.setValue(new_value)
            self.show_map()

    def zoom_map(self, factor):
        # Меняем spn
        new_spn1 = self.spn_spinbox1.value() * factor
        new_spn2 = self.spn_spinbox2.value() * factor

        new_spn1 = max(self.spn_spinbox1.minimum(), min(new_spn1, self.spn_spinbox1.maximum()))
        new_spn2 = max(self.spn_spinbox2.minimum(), min(new_spn2, self.spn_spinbox2.maximum()))

        self.spn_spinbox1.setValue(new_spn1)
        self.spn_spinbox2.setValue(new_spn2)

        self.update_z_from_spn()

        self.show_map()

    def update_z_from_spn(self):
        avg_spn = (self.spn1 + self.spn2) / 2

        if avg_spn <= 0:
            self.z = 20
            return

        raw_z = 20 - math.log2(avg_spn * 10)
        self.z = max(1, min(20, int(raw_z)))

    def print_address(self, address):
        self.post_code_checkbox.setEnabled(True)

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
            
            {('', f'''< div >
        < span > < b > Почтовый индекс:</b></span><br>
                <span style="font-size: 18px;">{post_code}</span>
            </div>''')[bool(post_code)]}

            <div style="border-top: 1px dashed gray;"></div>
        </div>
        '''

        self.address_text.setText(html_text)

    def print_biz_info(self, info):
        if not info:
            return

        self.post_code_checkbox.setEnabled(False)

        self.showing_biz = True

        name = info["name"]
        formatted = info['Address']['formatted']
        try:
            phone = info['Phones'][0]['formatted']
        except (KeyError, IndexError):
            phone = ''

        try:
            category = info['Categories'][0]['name']
        except (KeyError, IndexError):
            category = ''

        try:
            hours = info['Hours']['text']
        except (KeyError, IndexError):
            hours = ''

        html_text = f'''
                <div style="border: 2px solid blue; border-radius: 10px; padding: 15px;">
                    <h2 style="border-bottom: 2px solid blue;">{name}</h2>

                    <div>
                        <span><b>Адрес:</b></span><br>
                        <span style="font-size: 18px;">{formatted}</span>
                    </div>

                    < div >
                        <span style="font-size: 16px;">{category}</span>
                    </div>
                    
                    <div>
                        <span><b>Часы работы:</b></span><br>
                        <span style="font-size: 18px;">{hours}</span>
                    </div>
                    
                    <div>
                        <span><b>Телефон:</b></span><br>
                        <span style="font-size: 18px;">{phone}</span>
                    </div>

                    <div style="border-top: 1px dashed gray;"></div>
                </div>
                '''

        self.address_text.setText(html_text)

    def show_hide_postcode(self, event):
        self.print_address(self.current_address)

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

    def screen_to_geo(self, x, y):
        try:
            # Размеры картинки
            img_width = self.map_lbl.width()
            img_height = self.map_lbl.height()

            # Константы
            base_width = 600
            base_height = 450
            base_coord_to_geo_x = 0.0000428
            base_coord_to_geo_y = 0.0000428

            # Масштаб коэффициентов
            coord_to_geo_x = base_coord_to_geo_x * (base_width / img_width)
            coord_to_geo_y = base_coord_to_geo_y * (base_height / img_height)

            # Смещение
            dy = img_height // 2 - y
            dx = x - img_width // 2

            # Перевод в географические координаты
            lon = self.ll1 + dx * coord_to_geo_x * 2 ** (15 - self.z)
            lat = self.ll2 + dy * coord_to_geo_y * math.cos(math.radians(self.ll2)) * 2 ** (15 - self.z)

            # Корректировка границ
            if lon > 180:
                lon -= 360
            elif lon < -180:
                lon += 360

            if lat > 85:
                lat = 85
            elif lat < -85:
                lat = -85

            return round(lon, 6), round(lat, 6)

        except Exception as e:
            return None, None

    def find_object_by_click(self, lon, lat):
        self.showing_biz = False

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
        if a0.button() in (Qt.MouseButton.LeftButton, Qt.MouseButton.RightButton):
            widget_under_cursor = self.childAt(a0.pos())

            if widget_under_cursor:
                parent = widget_under_cursor
                while parent:
                    if parent == self.control_panel:
                        super().mousePressEvent(a0)
                        return
                    parent = parent.parent()

            map_pos = self.map_lbl.mapFrom(self, a0.pos())

            if 0 <= map_pos.x() <= self.map_lbl.width() and 0 <= map_pos.y() <= self.map_lbl.height():
                lon, lat = self.screen_to_geo(map_pos.x(), map_pos.y())

                if lon is not None and lat is not None:
                    if a0.button() == Qt.MouseButton.LeftButton:
                        self.find_object_by_click(lon, lat)
                    if a0.button() == Qt.MouseButton.RightButton:
                        self.search_biz(lon, lat)
                        self.show_map(skip_address=True)
                    return

        super().mousePressEvent(a0)
