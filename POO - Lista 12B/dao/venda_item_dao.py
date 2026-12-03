from dao.base_dao import BaseDAO
from models.venda_item import VendaItem


class VendaItemDAO(BaseDAO):

    def __init__(self):
        super().__init__("venda_itens.json", VendaItem)