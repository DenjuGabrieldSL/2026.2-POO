
class Cliente:

    def __init__(self, id: int, nome: str, email: str, fone: str, senha: str = ""):
        self.__id = id
        self.__nome = nome
        self.__email = email
        self.__fone = fone
        self.__senha = senha

    def get_id(self):
        return self.__id

    def get_nome(self):
        return self.__nome

    def get_email(self):
        return self.__email

    def get_fone(self):
        return self.__fone

    def get_senha(self):
        return self.__senha

    def set_id(self, id: int):
        self.__id = id

    def set_nome(self, nome: str):
        self.__nome = nome

    def set_email(self, email: str):
        self.__email = email

    def set_fone(self, fone: str):
        self.__fone = fone

    def set_senha(self, senha: str):
        self.__senha = senha

    def to_json(self):
        return {
            "id": self.__id,
            "nome": self.__nome,
            "email": self.__email,
            "fone": self.__fone,
            "senha": self.__senha
        }

    @staticmethod
    def from_json(dic: dict):
        return Cliente(
            dic["id"],
            dic["nome"],
            dic["email"],
            dic["fone"],
            dic.get("senha", "")
        )

    def __str__(self):
        return f"{self.__id} - {self.__nome} ({self.__email})"
