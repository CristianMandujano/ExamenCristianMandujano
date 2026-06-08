class Rectangulo(object):
    def __init__(self):
        self.base = 0
        self.altura = 0
        self.area = 0

    def calcularArea(self):
        self.area = self.base * self.altura
        return self.area
    

