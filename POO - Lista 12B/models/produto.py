class Produto:

    def __init__(self, id: int, descricao: str, preco: float,
                 id_categoria: int, estoque: int = 0):

        if not descricao or not descricao.strip():
            raise ValueError("A descrição do produto não pode ficar vazia.")

        if float(preco) < 0:
            raise ValueError("O preço do produto não pode ser negativo.")

        if int(estoque) < 0:
            raise ValueError("O estoque do produto não pode ser negativo.")

        self.__id = id
        self.__descricao = descricao.strip()
        self.__preco = float(preco)
        self.__id_categoria = id_categoria
        self.__estoque = int(estoque)

    def get_id(self):
        return self.__id

    def get_descricao(self):
        return self.__descricao

    def get_preco(self):
        return self.__preco

    def get_id_categoria(self):
        return self.__id_categoria

    def get_estoque(self):
        return self.__estoque

    def set_id(self, id):
        self.__id = id

    def set_descricao(self, descricao):
        if not descricao or not descricao.strip():
            raise ValueError("A descrição do produto não pode ficar vazia.")
        self.__descricao = descricao.strip()

    def set_preco(self, preco):
        if float(preco) < 0:
            raise ValueError("O preço do produto não pode ser negativo.")
        self.__preco = float(preco)

    def set_id_categoria(self, id_categoria):
        self.__id_categoria = id_categoria

    def set_estoque(self, estoque):
        if int(estoque) < 0:
            raise ValueError("O estoque não pode ser negativo.")
        self.__estoque = int(estoque)

    def to_json(self):
        return {
            "id": self.__id,
            "descricao": self.__descricao,
            "preco": round(self.__preco, 2),
            "id_categoria": self.__id_categoria,
            "estoque": self.__estoque
        }

    @staticmethod
    def from_json(dic):
        return Produto(
            dic["id"],
            dic["descricao"],
            dic["preco"],
            dic.get("id_categoria", 0),
            dic.get("estoque", 0)
        )

    def __str__(self):
        return (
            f"{self.__id} - {self.__descricao} "
            f"(R$ {self.__preco:.2f}) - Estoque: {self.__estoque}"
        )