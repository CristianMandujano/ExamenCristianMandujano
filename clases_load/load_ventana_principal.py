from PyQt5.QtWidgets import QMainWindow
from PyQt5 import uic
from clases_load.load_dialogo_circulo import DialogoCirculo
from clases_load.load_dialogo_rectangulo import DialogoRectangulo   
from clases_load.load_dialogo_triangulo import DialogoTriangulo

class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/menu_principal.ui", self)

        self.actionCirculo.triggered.connect(self.abrirDialogoCirculo)
        self.actionRectangulo.triggered.connect(self.abrirDialogoRectangulo)    
        self.actionTriagulo.triggered.connect(self.abrirDialogoTriangulo)
        self.btn_salir.triggered.connect(self.close)

    def abrirDialogoCirculo(self):
        dialogo = DialogoCirculo()
        dialogo.exec_()

    def abrirDialogoRectangulo(self):
        dialogo = DialogoRectangulo()
        dialogo.exec_()

    def abrirDialogoTriangulo(self):
        dialogo = DialogoTriangulo()
        dialogo.exec_()

