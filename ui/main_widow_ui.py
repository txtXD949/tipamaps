from PyQt6 import QtCore, QtGui, QtWidgets
from PyQt6.QtCore import QPropertyAnimation, QPoint, QEasingCurve
from PyQt6.QtWidgets import QGraphicsOpacityEffect

LIGHT_THEME = """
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
QCheckBox::indicator:disabled {
    background-color: #467FA4;
    border-color: #467FA4;
}
QFrame#control_panel {
    background-color: rgba(255, 255, 255, 0.95);
    border-right: 2px solid #3498db;
}
QStatusBar {
    color: #000
}
"""
DARK_THEME = """
QMainWindow {
    background-color: #1e1e1e;
}
QLabel {
    color: #e0e0e0;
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
    background-color: #404040;
    border-color: #4a9eff;
}
QPushButton:pressed {
    background-color: #555555;
}
QPushButton:checked {
    background-color: #1e3a5f;
    border-color: #4a9eff;
    color: #ffffff;
}
QLineEdit {
    background-color: #2d2d2d;
    color: #e0e0e0;
    border: 1px solid #404040;
    border-radius: 6px;
    padding: 6px 10px;
    font-size: 13px;
    selection-background-color: #4a9eff;
    selection-color: #ffffff;
    min-height: 20px;
}
QLineEdit:hover {
    border-color: #4a9eff;
    background-color: #353535;
}
QLineEdit:focus {
    border: 2px solid #4a9eff;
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
    selection-background-color: #4a9eff;
    selection-color: #ffffff;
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
    border-color: #4a9eff;
}
QDoubleSpinBox:focus {
    border: 2px solid #4a9eff;
    padding: 3px;
}
QCheckBox {
    color: #e0e0e0;
}
QCheckBox::indicator {
    width: 18px;
    height: 18px;
    border: 1px solid #404040;
    border-radius: 3px;
    background-color: #2d2d2d;
}
QCheckBox::indicator:hover {
    border-color: #4a9eff;
}
QCheckBox::indicator:checked {
    background-color: #4a9eff;
    border-color: #4a9eff;
}
QCheckBox::indicator:disabled {
    background-color: #467FA4;
    border-color: #467FA4;
}
QFrame#control_panel {
    background-color: rgba(45, 45, 45, 0.98);
    border-right: 2px solid #4a9eff;
}
QStatusBar {
    color: #fff
}
"""


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName('MainWindow')
        MainWindow.resize(600, 450)

        # Настройки размеров
        MainWindow.setMinimumSize(600, 450)
        self.aspect_ratio = 600 / 450
        self.resizing = False

        # Центральный виджет
        self.central_widget = QtWidgets.QWidget(parent=MainWindow)
        self.central_widget.setMinimumSize(600, 450)
        self.central_widget.setObjectName('centralwidget')
        self.central_widget.setFocusPolicy(QtCore.Qt.FocusPolicy.StrongFocus)

        # Слой центрального виджета
        self.main_layout = QtWidgets.QVBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

        # Карта
        self.map_lbl = QtWidgets.QLabel(parent=self.central_widget)
        self.map_lbl.setMinimumSize(600, 450)
        self.map_lbl.setScaledContents(True)
        self.map_lbl.setText('')
        self.map_lbl.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.map_lbl.setObjectName('map_lbl')
        self.main_layout.addWidget(self.map_lbl)

        # Панелька
        self.control_panel = QtWidgets.QFrame(self.central_widget)
        self.control_panel.setObjectName('control_panel')
        self.control_panel.setFixedWidth(350)
        self.control_panel.setFixedHeight(MainWindow.height())

        # Слой панельки
        self.panel_layout = QtWidgets.QVBoxLayout(self.control_panel)
        self.panel_layout.setContentsMargins(15, 15, 15, 15)
        self.panel_layout.setSpacing(10)

        # Заголовок с кнопкой закрытия
        self.header_layout = QtWidgets.QHBoxLayout()

        # Кнопка закрытия на панельке
        self.panel_close_btn = QtWidgets.QPushButton(self.control_panel)
        self.panel_close_btn.setText('☰')
        self.panel_close_btn.setObjectName('panel_close_btn')
        self.panel_close_btn.setFixedSize(30, 30)
        self.panel_close_btn.clicked.connect(self.toggle_panel)

        # Заголовок
        self.panel_title = QtWidgets.QLabel('TipaMaps')
        self.panel_title.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.panel_title.setStyleSheet("font-size: 18px; font-weight: bold;")

        # Спейсер
        self.header_spacer = QtWidgets.QWidget()
        self.header_spacer.setFixedSize(30, 30)
        self.header_spacer.setVisible(False)

        # Собираем заголовок
        self.header_layout.addWidget(self.panel_close_btn)
        self.header_layout.addWidget(self.panel_title)
        self.header_layout.addWidget(self.header_spacer)

        self.header_layout.setContentsMargins(0, 0, 30, 0)

        self.panel_layout.addLayout(self.header_layout)

        # Поиск
        self.search_line = QtWidgets.QLineEdit(parent=self.control_panel)
        self.search_line.setObjectName('search_line')
        self.search_line.setPlaceholderText('Введите название/адрес объекта...')
        self.panel_layout.addWidget(self.search_line)

        # Кнопочки
        self.buttons_layout = QtWidgets.QHBoxLayout()
        self.search_btn = QtWidgets.QPushButton(parent=self.control_panel)
        self.search_btn.setObjectName('search_btn')
        self.search_btn.setText('Искать')
        self.buttons_layout.addWidget(self.search_btn)

        self.clear_btn = QtWidgets.QPushButton(self.control_panel)
        self.clear_btn.setObjectName('clear_btn')
        self.clear_btn.setText('Очистить')
        self.buttons_layout.addWidget(self.clear_btn)

        self.panel_layout.addLayout(self.buttons_layout)

        # Координаты
        self.coords_label = QtWidgets.QLabel(self.control_panel)
        self.panel_layout.addWidget(self.coords_label)

        self.coords_layout = QtWidgets.QHBoxLayout()

        self.ll_spinbox1 = QtWidgets.QDoubleSpinBox(parent=self.control_panel)
        self.ll_spinbox1.setObjectName('ll_spinbox1')
        self.ll_spinbox1.setRange(-180, 180)
        self.ll_spinbox1.setDecimals(6)
        self.ll_spinbox1.setSingleStep(0.001)

        self.ll_spinbox2 = QtWidgets.QDoubleSpinBox(parent=self.control_panel)
        self.ll_spinbox2.setObjectName('ll_spinbox2')
        self.ll_spinbox2.setRange(-90, 90)
        self.ll_spinbox2.setDecimals(6)
        self.ll_spinbox2.setSingleStep(0.001)

        self.coords_layout.addWidget(QtWidgets.QLabel('Lon:'))
        self.coords_layout.addWidget(self.ll_spinbox1)
        self.coords_layout.addWidget(QtWidgets.QLabel('Lat:'))
        self.coords_layout.addWidget(self.ll_spinbox2)
        self.panel_layout.addLayout(self.coords_layout)

        # Масштаб
        self.scale_label = QtWidgets.QLabel('Масштаб (spn):')
        self.scale_label.setParent(self.control_panel)
        self.panel_layout.addWidget(self.scale_label)

        self.scale_layout = QtWidgets.QHBoxLayout()

        self.spn_spinbox1 = QtWidgets.QDoubleSpinBox(parent=self.control_panel)
        self.spn_spinbox1.setObjectName('spn_spinbox1')
        self.spn_spinbox1.setRange(0.001, 90)
        self.spn_spinbox1.setDecimals(6)
        self.spn_spinbox1.setSingleStep(0.001)

        self.spn_spinbox2 = QtWidgets.QDoubleSpinBox(parent=self.control_panel)
        self.spn_spinbox2.setObjectName('spn_spinbox2')
        self.spn_spinbox2.setRange(0.001, 90)
        self.spn_spinbox2.setDecimals(6)
        self.spn_spinbox2.setSingleStep(0.001)

        self.scale_layout.addWidget(QtWidgets.QLabel('X:'))
        self.scale_layout.addWidget(self.spn_spinbox1)
        self.scale_layout.addWidget(QtWidgets.QLabel('Y:'))
        self.scale_layout.addWidget(self.spn_spinbox2)
        self.panel_layout.addLayout(self.scale_layout)

        # Тема
        self.theme_layout = QtWidgets.QHBoxLayout()
        self.theme_layout.addWidget(QtWidgets.QLabel('Темная тема:'))
        self.checkBox = QtWidgets.QCheckBox(parent=self.control_panel)
        self.checkBox.setObjectName('checkBox')
        self.checkBox.setText('')

        self.theme_layout.addWidget(self.checkBox)
        self.theme_layout.addStretch()
        self.panel_layout.addLayout(self.theme_layout)

        # Почтовый индекс
        self.postcode_layout = QtWidgets.QHBoxLayout()
        self.post_code_lbl = QtWidgets.QLabel(parent=self.control_panel)
        self.post_code_lbl.setText('Почтовый индекс:')
        self.postcode_layout.addWidget(self.post_code_lbl)

        self.post_code_checkbox = QtWidgets.QCheckBox(parent=self.control_panel)
        self.post_code_checkbox.setChecked(True)
        self.postcode_layout.addWidget(self.post_code_checkbox)
        self.postcode_layout.addStretch()
        self.panel_layout.addLayout(self.postcode_layout)

        # Адрес
        self.address_label = QtWidgets.QLabel('Адрес объекта:')
        self.panel_layout.addWidget(self.address_label)

        self.address_text = QtWidgets.QTextBrowser(parent=self.control_panel)
        self.address_text.setObjectName('address_text')
        self.address_text.setMaximumHeight(150)
        self.panel_layout.addWidget(self.address_text)

        # На конец
        self.panel_layout.addStretch()

        # Настройка панельки
        self.control_panel.move(-350, 0)
        self.control_panel.show()
        self.panel_visible = False

        # Кнопка для панельки
        self.toggle_btn = QtWidgets.QPushButton('☰', self.map_lbl)
        self.toggle_btn.setObjectName('toggle_btn')
        self.toggle_btn.setGeometry(10, 10, 36, 36)

        # Ссылка на окно
        self.MainWindow = MainWindow

        # Настройка менюбара и статусбара
        self.menubar = QtWidgets.QMenuBar(parent=MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 802, 21))
        self.menubar.setObjectName('menubar')
        MainWindow.setMenuBar(self.menubar)

        self.statusbar = QtWidgets.QStatusBar(parent=MainWindow)
        self.statusbar.setObjectName('statusbar')
        MainWindow.setStatusBar(self.statusbar)

        MainWindow.setCentralWidget(self.central_widget)

        self.toggle_btn.clicked.connect(self.toggle_panel)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        # Затемнять карту при панельке
        self.opacity_effect = QGraphicsOpacityEffect()

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate('MainWindow', 'MainWindow'))
        self.search_btn.setText(_translate('MainWindow', 'Искать'))
        self.clear_btn.setText(_translate('MainWindow', 'Очистить'))

    def toggle_panel(self):
        if not hasattr(self, 'animation'):
            self.animation = QPropertyAnimation(self.control_panel, b'pos')
            self.animation.setDuration(300)
            self.animation.setEasingCurve(QEasingCurve.Type.OutCubic)

        if self.panel_visible:
            self.animation.setEndValue(QPoint(-350, 0))
            self.toggle_btn.setText('☰')
            self.panel_visible = False
            self.opacity_effect.setOpacity(1.0)
            self.map_lbl.setGraphicsEffect(self.opacity_effect)
        else:
            self.animation.setEndValue(QPoint(0, 0))
            self.toggle_btn.setText('☰')
            self.panel_visible = True
            self.opacity_effect.setOpacity(0.4)
            self.map_lbl.setGraphicsEffect(self.opacity_effect)

        self.animation.start()

    def apply_light_theme(self):
        self.setStyleSheet(LIGHT_THEME)

    def apply_dark_theme(self):
        self.setStyleSheet(DARK_THEME)

    def toggle_theme(self, state):
        if state == QtCore.Qt.CheckState.Checked.value:
            self.apply_dark_theme()
        else:
            self.apply_light_theme()

    def resizeEvent(self, event):
        self.control_panel.setFixedHeight(self.MainWindow.height())
        if self.panel_visible:
            self.control_panel.move(0, 0)
        else:
            self.control_panel.move(-350, 0)

        if self.resizing:
            return

        self.resizing = True

        new_size = event.size()
        new_width = new_size.width()
        new_height = new_size.height()

        dwidth = abs(new_width - self.width())
        dheight = abs(new_height - self.height())

        if dwidth > dheight:
            correct_height = int(new_width / self.aspect_ratio)
            self.resize(new_width, correct_height)
        else:
            correct_width = int(new_height * self.aspect_ratio)
            self.resize(correct_width, new_height)

        self.resizing = False
