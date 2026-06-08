class Triangulo(object):
    def __init__(self):
        self.base = 0
        self.altura = 0
        self.area = 0

    def calcularArea(self):
        self.area = (self.base * self.altura) / 2
        return self.area


