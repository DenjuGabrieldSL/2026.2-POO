class Frete:

    def __init__(self, d: float, p: float):
        self.__distancia = d
        self.__peso = p

    def get_distancia(self):
        return self.__distancia

    def get_peso(self):
        return self.__peso

    def valor_frete(self):
        return self.__distancia * self.__peso * 0.01

    def __str__(self):
        return f"Frete - Distância: {self.__distancia} km | Peso: {self.__peso} kg"


class FreteExpresso(Frete):

    def __init__(self, d: float, p: float, s: float):
        super().__init__(d, p)
        self.__seguro = s

    def get_seguro(self):
        return self.__seguro

    def valor_frete(self):
        return 2 * super().valor_frete() + 0.01 * self.__seguro

    def __str__(self):
        return f"{super().__str__()} | Seguro: R$ {self.__seguro:.2f}"