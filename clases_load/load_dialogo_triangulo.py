from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.triangulo import Triangulo

class DialogoTriangulo(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/dialogo_triangulo.ui", self)
        self.btn_calcular.clicked.connect(self.calcularArea)

    def calcularArea(self):
        mi_triangulo = Triangulo()
        mi_triangulo.base = float(self.txt_base.text())
        mi_triangulo.altura = float(self.txt_altura.text())
        area = mi_triangulo.calcularArea()
        self.lbl_resultado.setText(f"El área del triángulo es: {area}")

