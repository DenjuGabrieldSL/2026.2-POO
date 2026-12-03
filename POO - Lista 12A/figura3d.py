import math
from abc import ABC, abstractmethod


class Figura3D(ABC):

    @abstractmethod
    def get_volume(self):
        pass


class Esfera(Figura3D):

    def __init__(self, raio: float):
        self.__raio = raio

    def get_raio(self):
        return self.__raio

    def get_volume(self):
        return 4 / 3 * math.pi * self.__raio ** 3

    def __str__(self):
        return f"Esfera - Raio: {self.__raio}"


class Cubo(Figura3D):

    def __init__(self, lado: float):
        self.__lado = lado

    def get_lado(self):
        return self.__lado

    def get_volume(self):
        return self.__lado ** 3

    def __str__(self):
        return f"Cubo - Lado: {self.__lado}"