from PyQt6 import QtCore, QtGui, QtWidgets


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(802, 900)
        self.centralwidget = QtWidgets.QWidget(parent=MainWindow)
        self.centralwidget.setMinimumSize(QtCore.QSize(802, 900))
        self.centralwidget.setObjectName("centralwidget")
        self.centralwidget.setFocusPolicy(QtCore.Qt.FocusPolicy.StrongFocus)
        self.horizontalLayout_2 = QtWidgets.QHBoxLayout(self.centralwidget)
        self.horizontalLayout_2.setObjectName("horizontalLayout_2")
        self.verticalLayout = QtWidgets.QVBoxLayout()
        self.verticalLayout.setObjectName("verticalLayout")
        self.horizontalLayout_3 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_3.setObjectName("horizontalLayout_3")
        self.verticalLayout_2 = QtWidgets.QVBoxLayout()
        self.verticalLayout_2.setObjectName("verticalLayout_2")
        self.horizontalLayout_4 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_4.setObjectName("horizontalLayout_4")
        self.horizontalLayout_5 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_5.setObjectName("horizontalLayout_5")
        self.ll_lbl = QtWidgets.QLabel(parent=self.centralwidget)
        self.ll_lbl.setObjectName("ll_lbl")
        self.ll_lbl.setFocusPolicy(QtCore.Qt.FocusPolicy.NoFocus)
        self.horizontalLayout_4.addWidget(self.ll_lbl)
        self.ll_spinbox2 = QtWidgets.QDoubleSpinBox(parent=self.centralwidget)
        self.ll_spinbox2.setObjectName("ll_spinbox2")
        self.horizontalLayout_4.addWidget(self.ll_spinbox2)
        self.ll_spinbox1 = QtWidgets.QDoubleSpinBox(parent=self.centralwidget)
        self.ll_spinbox1.setObjectName("ll_spinbox1")
        self.horizontalLayout_4.addWidget(self.ll_spinbox1)
        self.verticalLayout_2.addLayout(self.horizontalLayout_4)
        self.horizontalLayout_6 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_6.setObjectName("horizontalLayout_6")
        self.spn_lbl = QtWidgets.QLabel(parent=self.centralwidget)
        self.spn_lbl.setObjectName("spn_lbl")
        self.spn_lbl.setFocusPolicy(QtCore.Qt.FocusPolicy.NoFocus)
        self.horizontalLayout_6.addWidget(self.spn_lbl)
        self.spn_spinbox1 = QtWidgets.QDoubleSpinBox(parent=self.centralwidget)
        self.spn_spinbox1.setObjectName("spn_spinbox1")
        self.horizontalLayout_6.addWidget(self.spn_spinbox1)
        self.spn_spinbox2 = QtWidgets.QDoubleSpinBox(parent=self.centralwidget)
        self.spn_spinbox2.setObjectName("spn_spinbox2")
        self.horizontalLayout_6.addWidget(self.spn_spinbox2)
        self.verticalLayout_2.addLayout(self.horizontalLayout_6)
        self.verticalLayout_2.setStretch(0, 1)
        self.verticalLayout_2.setStretch(1, 1)
        self.horizontalLayout_3.addLayout(self.verticalLayout_2)
        self.verticalLayout_4 = QtWidgets.QVBoxLayout()
        self.verticalLayout_4.setObjectName("verticalLayout_4")
        self.search_le = QtWidgets.QLineEdit(parent=self.centralwidget)
        self.search_le.setObjectName("search_le")
        self.verticalLayout_4.addWidget(self.search_le)
        self.search_btn = QtWidgets.QPushButton(parent=self.centralwidget)
        self.search_btn.setObjectName("search_btn")
        self.horizontalLayout_5.addWidget(self.search_btn)
        self.clear_btn = QtWidgets.QPushButton(parent=self.centralwidget)
        self.clear_btn.setObjectName("clear_btn")
        self.horizontalLayout_5.addWidget(self.clear_btn)
        self.verticalLayout_4.addLayout(self.horizontalLayout_5)
        self.horizontalLayout_3.addLayout(self.verticalLayout_4)
        spacerItem = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Policy.Expanding,
                                           QtWidgets.QSizePolicy.Policy.Minimum)
        self.horizontalLayout_3.addItem(spacerItem)
        self.checkBox = QtWidgets.QCheckBox(parent=self.centralwidget)
        self.checkBox.setStyleSheet("QCheckBox {\n"
                                    "    spacing: 5px;\n"
                                    "}\n"
                                    "QCheckBox::indicator {\n"
                                    "    width: 50px;\n"
                                    "    height: 25px;\n"
                                    "    border-radius: 13px;\n"
                                    "    border: 1px solid #999;\n"
                                    "}\n"
                                    "QCheckBox::indicator:unchecked {\n"
                                    "    background-color: #262626;\n"
                                    "}\n"
                                    "QCheckBox::indicator:checked {\n"
                                    "    background-color: #ccc;\n"
                                    "    border: 1px solid #ccc;\n"
                                    "}\n"
                                    "QCheckBox::indicator:unchecked:hover {\n"
                                    "    background-color: #383838;\n"
                                    "}\n"
                                    "QCheckBox::indicator:checked:hover {\n"
                                    "    background-color: #ddd;\n"
                                    "}")
        self.checkBox.setText("")
        self.checkBox.setObjectName("checkBox")
        self.horizontalLayout_3.addWidget(self.checkBox)
        self.horizontalLayout_3.setStretch(0, 2)
        self.horizontalLayout_3.setStretch(1, 6)
        self.verticalLayout.addLayout(self.horizontalLayout_3)
        self.map_lbl = QtWidgets.QLabel(parent=self.centralwidget)
        self.map_lbl.setText("")
        self.map_lbl.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.map_lbl.setObjectName("map_lbl")
        self.verticalLayout.addWidget(self.map_lbl)
        self.verticalLayout.setStretch(0, 1)
        self.verticalLayout.setStretch(1, 6)
        self.verticalLayout.setStretch(2, 1)
        self.verticalLayout.setStretch(3, 1)
        self.horizontalLayout_2.addLayout(self.verticalLayout)

        self.address_text = QtWidgets.QTextBrowser(parent=self.centralwidget)
        self.verticalLayout.addWidget(self.address_text)

        self.post_code_lbl = QtWidgets.QLabel(parent=self.centralwidget)
        self.post_code_lbl.setText('Почтовый индекс:')
        self.post_code_checkbox = QtWidgets.QCheckBox(parent=self.centralwidget)
        self.post_code_checkbox.setChecked(True)
        self.horizontalLayout_6 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_6.addWidget(self.post_code_lbl)
        self.horizontalLayout_6.addWidget(self.post_code_checkbox)
        self.verticalLayout.addLayout(self.horizontalLayout_6)
        self.horizontalLayout_6.setAlignment(QtCore.Qt.AlignmentFlag.AlignLeft)


        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(parent=MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 802, 21))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(parent=MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.ll_lbl.setText(_translate("MainWindow", "Координаты:"))
        self.spn_lbl.setText(_translate("MainWindow", "Масштаб:"))
        self.search_btn.setText(_translate("MainWindow", "Искать"))
        self.clear_btn.setText(_translate("MainWindow", "Очистить"))
