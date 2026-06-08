from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.rectangulo import Rectangulo


class DialogoRectangulo(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/dialogo_rectangulo.ui", self)
        self.btn_calcular.clicked.connect(self.calcularArea)

    def calcularArea(self):
        mi_rectangulo = Rectangulo()
        mi_rectangulo.base = float(self.txt_base.text())
        mi_rectangulo.altura = float(self.txt_altura.text())
        area = mi_rectangulo.calcularArea()
        self.lbl_resultado.setText(f"El área del rectángulo es: {area}")