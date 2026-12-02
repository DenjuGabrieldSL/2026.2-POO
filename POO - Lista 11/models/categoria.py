class Categoria:

    def __init__(self, id: int, descricao: str):

        if not descricao or not descricao.strip():
            raise ValueError("A descrição da categoria não pode ficar vazia.")

        self.__id = id
        self.__descricao = descricao.strip()

    def get_id(self):
        return self.__id

    def get_descricao(self):
        return self.__descricao

    def set_id(self, id):
        self.__id = id

    def set_descricao(self, descricao):
        if not descricao or not descricao.strip():
            raise ValueError("A descrição da categoria não pode ficar vazia.")
        self.__descricao = descricao.strip()

    def to_json(self):
        return {
            "id": self.__id,
            "descricao": self.__descricao
        }

    @staticmethod
    def from_json(dic):
        return Categoria(dic["id"], dic["descricao"])

    def __str__(self):
        return f"{self.__id} - {self.__descricao}"