# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ui_repaso2.ui'
##
## Created by: Qt User Interface Compiler version 6.9.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QLineEdit,
    QMainWindow, QMenuBar, QPushButton, QSizePolicy,
    QStatusBar, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.line_nombre = QLineEdit(self.centralwidget)
        self.line_nombre.setObjectName(u"line_nombre")
        self.line_nombre.setGeometry(QRect(130, 70, 113, 21))
        self.combo_rol = QComboBox(self.centralwidget)
        self.combo_rol.addItem("")
        self.combo_rol.addItem("")
        self.combo_rol.addItem("")
        self.combo_rol.setObjectName(u"combo_rol")
        self.combo_rol.setGeometry(QRect(130, 140, 80, 24))
        self.check_1 = QCheckBox(self.centralwidget)
        self.check_1.setObjectName(u"check_1")
        self.check_1.setGeometry(QRect(130, 230, 161, 20))
        self.btb_enviar = QPushButton(self.centralwidget)
        self.btb_enviar.setObjectName(u"btb_enviar")
        self.btb_enviar.setGeometry(QRect(140, 320, 131, 31))
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 33))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.line_nombre.setText(QCoreApplication.translate("MainWindow", u"Nombre", None))
        self.combo_rol.setItemText(0, QCoreApplication.translate("MainWindow", u"Profe", None))
        self.combo_rol.setItemText(1, QCoreApplication.translate("MainWindow", u"Alumno", None))
        self.combo_rol.setItemText(2, QCoreApplication.translate("MainWindow", u"Invitado", None))

        self.check_1.setText(QCoreApplication.translate("MainWindow", u"Acepto Condiciones", None))
        self.btb_enviar.setText(QCoreApplication.translate("MainWindow", u"Enviar", None))
    # retranslateUi

