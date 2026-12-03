import os
import sys
import tempfile

# Usa uma pasta temporária para não sujar os JSONs reais do projeto
RAIZ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, RAIZ)
os.chdir(tempfile.mkdtemp())

from dao.base_dao import BaseDAO
from dao.cliente_dao import ClienteDAO
from dao.categoria_dao import CategoriaDAO
from dao.produto_dao import ProdutoDAO
from dao.venda_dao import VendaDAO
from dao.venda_item_dao import VendaItemDAO

from models.categoria import Categoria
from models.produto import Produto
from service import Service

DAOS = [ClienteDAO, CategoriaDAO, ProdutoDAO, VendaDAO, VendaItemDAO]


def teste_heranca():
    for dao in DAOS:
        assert issubclass(dao, BaseDAO), f"{dao.__name__} não herda de BaseDAO"
    # get_instancia deve vir do BaseDAO, não das subclasses
    for dao in DAOS:
        assert "get_instancia" not in dao.__dict__, \
            f"{dao.__name__} ainda define get_instancia"
        assert "_instancia" not in dao.__dict__, \
            f"{dao.__name__} ainda define _instancia"
    print("OK - herança")


def teste_singleton():
    assert ClienteDAO.get_instancia() is ClienteDAO.get_instancia()
    assert type(ClienteDAO.get_instancia()) is ClienteDAO
    assert type(ProdutoDAO.get_instancia()) is ProdutoDAO
    assert ClienteDAO.get_instancia() is not ProdutoDAO.get_instancia()
    print("OK - singleton por subclasse")


def teste_crud_categoria():
    dao = CategoriaDAO.get_instancia()

    dao.inserir(Categoria(0, "Eletrônicos"))
    dao.inserir(Categoria(0, "Livros"))
    assert [c.get_id() for c in dao.listar()] == [1, 2]

    assert dao.listar_id(2).get_descricao() == "Livros"
    assert dao.listar_id(99) is None

    dao.atualizar(Categoria(2, "Livros e Revistas"))
    assert dao.listar_id(2).get_descricao() == "Livros e Revistas"

    dao.excluir(dao.listar_id(1))
    assert len(dao.listar()) == 1

    assert os.path.exists("categorias.json")
    # uma instância nova lê do arquivo e enxerga os mesmos dados
    assert len(CategoriaDAO().listar()) == 1
    print("OK - CRUD e persistência de categoria")


def teste_crud_produto():
    dao = ProdutoDAO.get_instancia()
    dao.inserir(Produto(0, "Mouse", 50.0, 2, 10))
    p = dao.listar_id(1)
    assert p.get_descricao() == "Mouse"
    assert p.get_estoque() == 10
    assert os.path.exists("produtos.json")
    print("OK - CRUD de produto")


def teste_service_fluxo_completo():
    # admin
    Service.garantir_admin()
    assert Service.autenticar("admin", "admin") is not None
    assert Service.autenticar("admin", "errada") is None

    # cliente
    Service.conta_abrir("Ana", "ana@email.com", "9999", "123")
    ana = Service.autenticar("ana@email.com", "123")
    assert ana is not None

    # compra
    Service.produto_inserir("Teclado", 100.0, 2, 5)
    teclado = [p for p in Service.produto_listar()
               if p.get_descricao() == "Teclado"][0]

    venda = Service.comprar_carrinho(
        ana.get_id(),
        [{"id_produto": teclado.get_id(), "quantidade": 2}]
    )
    assert venda.get_total() == 200.0
    assert Service.produto_listar_id(teclado.get_id()).get_estoque() == 3
    assert len(Service.minhas_compras(ana.get_id())) == 1
    assert len(Service.venda_itens_listar()) == 1

    # estoque insuficiente
    try:
        Service.comprar_carrinho(
            ana.get_id(),
            [{"id_produto": teclado.get_id(), "quantidade": 99}]
        )
        assert False, "deveria ter lançado ValueError"
    except ValueError:
        pass

    # não pode excluir cliente com compras
    try:
        Service.cliente_excluir(ana.get_id())
        assert False, "deveria ter lançado ValueError"
    except ValueError:
        pass

    print("OK - fluxo completo do Service")


if __name__ == "__main__":
    teste_heranca()
    teste_singleton()
    teste_crud_categoria()
    teste_crud_produto()
    teste_service_fluxo_completo()
    print("\nTodos os testes passaram!")