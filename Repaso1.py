import sys

from PySide6.QtWidgets import QWidget, QLabel, QApplication, QMainWindow

from ui_repaso1 import Ui_MainWindow
from PySide6.QtCore import Qt

class Repaso1(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        # Acceder al QLabel por su objectName
        self.lbl_1: QLabel
        self.lbl_1.setAlignment(Qt.AlignCenter)

if __name__ == "__main__":
    print("Arrancado")  # Imprime al iniciar

    app = QApplication(sys.argv)
    ventana = Repaso1()
    ventana.show()
    sys.exit(app.exec_())