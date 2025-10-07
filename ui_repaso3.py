# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ui_repaso3.ui'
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
from PySide6.QtWidgets import (QApplication, QListWidget, QListWidgetItem, QMainWindow,
    QMenuBar, QProgressBar, QPushButton, QSizePolicy,
    QStatusBar, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.progress_1 = QProgressBar(self.centralwidget)
        self.progress_1.setObjectName(u"progress_1")
        self.progress_1.setGeometry(QRect(210, 100, 231, 23))
        self.progress_1.setValue(24)
        self.list_1 = QListWidget(self.centralwidget)
        QListWidgetItem(self.list_1)
        QListWidgetItem(self.list_1)
        QListWidgetItem(self.list_1)
        self.list_1.setObjectName(u"list_1")
        self.list_1.setGeometry(QRect(180, 220, 256, 192))
        self.btn_iniciar = QPushButton(self.centralwidget)
        self.btn_iniciar.setObjectName(u"btn_iniciar")
        self.btn_iniciar.setGeometry(QRect(250, 130, 79, 24))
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

        __sortingEnabled = self.list_1.isSortingEnabled()
        self.list_1.setSortingEnabled(False)
        ___qlistwidgetitem = self.list_1.item(0)
        ___qlistwidgetitem.setText(QCoreApplication.translate("MainWindow", u"Tarea 1", None));
        ___qlistwidgetitem1 = self.list_1.item(1)
        ___qlistwidgetitem1.setText(QCoreApplication.translate("MainWindow", u"Tarea 2", None));
        ___qlistwidgetitem2 = self.list_1.item(2)
        ___qlistwidgetitem2.setText(QCoreApplication.translate("MainWindow", u"Tarea 3", None));
        self.list_1.setSortingEnabled(__sortingEnabled)

        self.btn_iniciar.setText(QCoreApplication.translate("MainWindow", u"Inciar", None))
    # retranslateUi

