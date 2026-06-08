class Circulo(object):
    def __init__(self):
        self.radio = 0
        self.area = 0

    def calcularArea(self):
        self.area = 3.1416 * self.radio ** 2
        return self.area


