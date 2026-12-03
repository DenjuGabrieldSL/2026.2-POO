from dao.base_dao import BaseDAO
from models.cliente import Cliente


class ClienteDAO(BaseDAO):

    def __init__(self):
        super().__init__("clientes.json", Cliente)