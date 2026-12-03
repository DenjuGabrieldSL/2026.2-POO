from dao.base_dao import BaseDAO
from models.produto import Produto


class ProdutoDAO(BaseDAO):

    def __init__(self):
        super().__init__("produtos.json", Produto)