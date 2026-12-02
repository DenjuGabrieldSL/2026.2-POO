class Cliente:

    def __init__(self, id: int, nome: str, email: str,
                 fone: str, senha: str = ""):

        if not nome or not nome.strip():
            raise ValueError("O nome do cliente não pode ficar vazio.")

        if not email or not email.strip():
            raise ValueError("O e-mail do cliente não pode ficar vazio.")

        if not senha or not senha.strip():
            raise ValueError("A senha do cliente não pode ficar vazia.")

        self.__id = id
        self.__nome = nome.strip()
        self.__email = email.strip().lower()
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

    def set_id(self, id):
        self.__id = id

    def set_nome(self, nome):
        if not nome or not nome.strip():
            raise ValueError("O nome do cliente não pode ficar vazio.")
        self.__nome = nome.strip()

    def set_email(self, email):
        if not email or not email.strip():
            raise ValueError("O e-mail do cliente não pode ficar vazio.")
        self.__email = email.strip().lower()

    def set_fone(self, fone):
        self.__fone = fone

    def set_senha(self, senha):
        if not senha or not senha.strip():
            raise ValueError("A senha do cliente não pode ficar vazia.")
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
    def from_json(dic):
        return Cliente(
            dic["id"],
            dic["nome"],
            dic["email"],
            dic["fone"],
            dic.get("senha", "")
        )

    def __str__(self):
        return f"{self.__id} - {self.__nome} ({self.__email})"