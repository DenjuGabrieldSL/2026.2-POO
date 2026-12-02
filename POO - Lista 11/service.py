
import hashlib
import hmac

from models.cliente import Cliente
from models.categoria import Categoria
from models.produto import Produto
from models.venda import Venda
from models.venda_item import VendaItem

from dao.cliente_dao import ClienteDAO
from dao.categoria_dao import CategoriaDAO
from dao.produto_dao import ProdutoDAO
from dao.venda_dao import VendaDAO
from dao.venda_item_dao import VendaItemDAO


class Service:

    # CARRINHOS ATIVOS
    carrinhos_ativos = {}

    # AUTENTICAÇÃO

    @staticmethod
    def senha_gerar(senha):
        salt = hashlib.sha256(
            hashlib.sha256(senha.encode()).digest()
        ).hexdigest()[:32]

        resultado = hashlib.pbkdf2_hmac(
            "sha256", senha.encode(), salt.encode(), 200000
        ).hex()

        return f"pbkdf2${salt}${resultado}"

    @staticmethod
    def senha_validar(senha, senha_salva):
        if not senha_salva:
            return False

        if senha_salva.startswith("pbkdf2$"):
            try:
                _, salt, esperado = senha_salva.split("$")
                atual = hashlib.pbkdf2_hmac(
                    "sha256", senha.encode(), salt.encode(), 200000
                ).hex()
                return hmac.compare_digest(atual, esperado)
            except ValueError:
                return False

        return hmac.compare_digest(senha, senha_salva)

    @staticmethod
    def garantir_admin():
        dao = ClienteDAO.get_instancia()

        for cliente in dao.listar():
            if cliente.get_email().strip().lower() == "admin":
                if not cliente.get_senha():
                    cliente.set_senha(Service.senha_gerar("admin"))
                    dao.atualizar(cliente)
                return

        admin = Cliente(
            0, "Administrador", "admin", "",
            Service.senha_gerar("admin")
        )
        dao.inserir(admin)

    @staticmethod
    def autenticar(email, senha):
        Service.garantir_admin()
        email = email.strip().lower()

        for cliente in ClienteDAO.get_instancia().listar():
            if cliente.get_email().strip().lower() == email:
                if Service.senha_validar(senha, cliente.get_senha()):
                    if not cliente.get_senha().startswith("pbkdf2$"):
                        cliente.set_senha(Service.senha_gerar(senha))
                        ClienteDAO.get_instancia().atualizar(cliente)
                    return cliente
                return None
        return None

    @staticmethod
    def conta_abrir(nome, email, fone, senha):
        nome = nome.strip()
        email = email.strip().lower()

        if not nome or not email or not senha:
            raise ValueError("Preencha todos os campos obrigatórios.")

        if email == "admin":
            raise ValueError("E-mail reservado ao administrador.")

        for cliente in ClienteDAO.get_instancia().listar():
            if cliente.get_email().strip().lower() == email:
                raise ValueError("Este e-mail já está cadastrado.")

        cliente = Cliente(
            0, nome, email, fone, Service.senha_gerar(senha)
        )
        ClienteDAO.get_instancia().inserir(cliente)

    # CLIENTES

    @staticmethod
    def cliente_listar():
        return ClienteDAO.get_instancia().listar()

    @staticmethod
    def cliente_inserir(nome, email, fone, senha=""):
        email = email.strip().lower()

        for c in ClienteDAO.get_instancia().listar():
            if c.get_email().strip().lower() == email:
                raise ValueError("Já existe um cliente com esse e-mail.")

        cliente = Cliente(
            0, nome, email, fone, Service.senha_gerar(senha)
        )
        ClienteDAO.get_instancia().inserir(cliente)

    @staticmethod
    def cliente_atualizar(id, nome, email, fone):
        dao = ClienteDAO.get_instancia()
        antigo = dao.listar_id(id)

        if antigo is None:
            raise ValueError("Cliente não encontrado.")

        email = email.strip().lower()

        for c in dao.listar():
            if c.get_id() != id and c.get_email().strip().lower() == email:
                raise ValueError("Este e-mail já pertence a outro cliente.")

        cliente = Cliente(id, nome, email, fone, antigo.get_senha())
        dao.atualizar(cliente)

    @staticmethod
    def cliente_excluir(id):
        dao = ClienteDAO.get_instancia()
        cliente = dao.listar_id(id)

        if cliente is None:
            raise ValueError("Cliente não encontrado.")

        if Service.minhas_compras(id):
            raise ValueError("Não é possível excluir: cliente possui vendas.")

        if Service.carrinhos_ativos.get(id):
            raise ValueError("Não é possível excluir: cliente possui itens no carrinho.")

        dao.excluir(cliente)

    # CATEGORIAS

    @staticmethod
    def categoria_listar():
        return CategoriaDAO.get_instancia().listar()

    @staticmethod
    def categoria_inserir(descricao):
        descricao = descricao.strip()

        for c in CategoriaDAO.get_instancia().listar():
            if c.get_descricao().strip().lower() == descricao.lower():
                raise ValueError("Essa categoria já está cadastrada.")

        CategoriaDAO.get_instancia().inserir(Categoria(0, descricao))

    @staticmethod
    def categoria_atualizar(id, descricao):
        dao = CategoriaDAO.get_instancia()
        atual = dao.listar_id(id)

        if atual is None:
            raise ValueError("Categoria não encontrada.")

        descricao = descricao.strip()

        for c in dao.listar():
            if c.get_id() != id and c.get_descricao().strip().lower() == descricao.lower():
                raise ValueError("Já existe uma categoria com essa descrição.")

        dao.atualizar(Categoria(id, descricao))

    @staticmethod
    def categoria_excluir(id):
        dao = CategoriaDAO.get_instancia()
        categoria = dao.listar_id(id)

        if categoria is None:
            raise ValueError("Categoria não encontrada.")

        for produto in ProdutoDAO.get_instancia().listar():
            if produto.get_id_categoria() == id:
                raise ValueError("Não é possível excluir: existem produtos nessa categoria.")

        dao.excluir(categoria)

    # PRODUTOS

    @staticmethod
    def produto_listar():
        return ProdutoDAO.get_instancia().listar()

    @staticmethod
    def produto_listar_id(id):
        return ProdutoDAO.get_instancia().listar_id(id)

    @staticmethod
    def produto_inserir(descricao, preco, id_categoria, estoque=0):
        descricao = descricao.strip()

        for p in ProdutoDAO.get_instancia().listar():
            if p.get_descricao().strip().lower() == descricao.lower():
                raise ValueError("Esse produto já está cadastrado.")

        produto = Produto(0, descricao, preco, id_categoria, estoque)
        ProdutoDAO.get_instancia().inserir(produto)

    @staticmethod
    def produto_atualizar(id, descricao, preco, id_categoria, estoque=0):
        dao = ProdutoDAO.get_instancia()
        atual = dao.listar_id(id)

        if atual is None:
            raise ValueError("Produto não encontrado.")

        descricao = descricao.strip()

        for p in dao.listar():
            if p.get_id() != id and p.get_descricao().strip().lower() == descricao.lower():
                raise ValueError("Já existe um produto com essa descrição.")

        produto = Produto(id, descricao, preco, id_categoria, estoque)
        dao.atualizar(produto)

    @staticmethod
    def produto_excluir(id):
        dao = ProdutoDAO.get_instancia()
        produto = dao.listar_id(id)

        if produto is None:
            raise ValueError("Produto não encontrado.")

        for item in VendaItemDAO.get_instancia().listar():
            if item.get_id_produto() == id:
                raise ValueError("Não é possível excluir: produto já foi vendido.")

        for carrinho in Service.carrinhos_ativos.values():
            for item in carrinho:
                if item["id_produto"] == id:
                    raise ValueError("Não é possível excluir: produto está em um carrinho.")

        dao.excluir(produto)

    @staticmethod
    def produto_reajustar(percentual):
        percentual = float(percentual)

        if percentual == 0:
            raise ValueError("O percentual de reajuste não pode ser zero.")

        dao = ProdutoDAO.get_instancia()
        fator = 1 + percentual / 100

        if fator < 0:
            raise ValueError("O reajuste não pode gerar preço negativo.")

        for produto in dao.listar():
            produto.set_preco(produto.get_preco() * fator)
            dao.atualizar(produto)

    # VENDAS

    @staticmethod
    def venda_listar():
        return VendaDAO.get_instancia().listar()

    @staticmethod
    def venda_itens_listar():
        return VendaItemDAO.get_instancia().listar()

    @staticmethod
    def minhas_compras(id_cliente):
        return [
            venda for venda in VendaDAO.get_instancia().listar()
            if venda.get_id_cliente() == id_cliente
        ]

    @staticmethod
    def carrinho_atualizar(id_cliente, carrinho):
        Service.carrinhos_ativos[id_cliente] = list(carrinho)

    @staticmethod
    def comprar_carrinho(id_cliente, carrinho):
        if not carrinho:
            raise ValueError("O carrinho está vazio.")

        dao_produto = ProdutoDAO.get_instancia()
        itens = []
        total = 0

        # VALIDAR TODOS OS ITENS ANTES DE REGISTRAR A VENDA
        for item in carrinho:
            produto = dao_produto.listar_id(item["id_produto"])
            quantidade = int(item["quantidade"])

            if produto is None:
                raise ValueError("Produto não encontrado.")

            if quantidade <= 0:
                raise ValueError("Quantidade inválida.")

            if quantidade > produto.get_estoque():
                raise ValueError(
                    f"Estoque insuficiente para {produto.get_descricao()}."
                )

            preco = produto.get_preco()
            itens.append((produto, quantidade, preco))
            total += preco * quantidade

        venda = Venda(0, id_cliente=id_cliente, total=total)
        VendaDAO.get_instancia().inserir(venda)

        for produto, quantidade, preco in itens:
            item_venda = VendaItem(
                0, venda.get_id(), produto.get_id(), quantidade, preco
            )
            VendaItemDAO.get_instancia().inserir(item_venda)

            produto.set_estoque(produto.get_estoque() - quantidade)
            dao_produto.atualizar(produto)

        Service.carrinhos_ativos[id_cliente] = []
        return venda
