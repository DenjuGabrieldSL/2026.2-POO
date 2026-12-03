import math


class Retangulo:

    def __init__(self, b: float, h: float):
        self.__b = b
        self.__h = h

    def get_base(self):
        return self.__b

    def get_altura(self):
        return self.__h

    def calc_area(self):
        return self.__b * self.__h

    def calc_diagonal(self):
        return math.sqrt(self.__b ** 2 + self.__h ** 2)

    def __str__(self):
        return f"Retângulo - Base: {self.__b} | Altura: {self.__h}"


class Quadrado(Retangulo):

    def __init__(self, l: float):
        super().__init__(l, l)

    def __str__(self):
        return f"Quadrado - Lado: {self.get_base()}"