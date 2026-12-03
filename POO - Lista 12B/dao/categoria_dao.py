from dao.base_dao import BaseDAO
from models.categoria import Categoria


class CategoriaDAO(BaseDAO):

    def __init__(self):
        super().__init__("categorias.json", Categoria)