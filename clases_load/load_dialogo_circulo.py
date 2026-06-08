from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.circulo import Circulo

class DialogoCirculo(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/dialogo_circulo.ui", self)
        self.btn_calcular.clicked.connect(self.calcularArea)

    def calcularArea(self):
        mi_circulo = Circulo()
        mi_circulo.radio = float(self.txt_radio.text())
        area = mi_circulo.calcularArea()
        self.lbl_resultado.setText(f"El área del círculo es: {area}")