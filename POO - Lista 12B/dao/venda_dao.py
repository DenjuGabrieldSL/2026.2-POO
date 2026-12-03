from dao.base_dao import BaseDAO
from models.venda import Venda


class VendaDAO(BaseDAO):

    def __init__(self):
        super().__init__("vendas.json", Venda)