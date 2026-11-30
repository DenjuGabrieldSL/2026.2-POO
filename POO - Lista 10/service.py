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

    # AUTENTICAÇÃO

    @staticmethod
    def senha_gerar(senha):
        salt = hashlib.sha256(
            hashlib.sha256(senha.encode()).digest()
        ).hexdigest()[:32]

        resultado = hashlib.pbkdf2_hmac(
            "sha256",
            senha.encode(),
            salt.encode(),
            200000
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
                    "sha256",
                    senha.encode(),
                    salt.encode(),
                    200000
                ).hex()

                return hmac.compare_digest(atual, esperado)

            except ValueError:
                return False

        return hmac.compare_digest(senha, senha_salva)

    @staticmethod
    def garantir_admin():
        clientes = ClienteDAO.get_instancia().listar()

        for cliente in clientes:
            if cliente.get_email().strip().lower() == "admin":
                if not cliente.get_senha():
                    cliente.set_senha(Service.senha_gerar("admin"))
                    ClienteDAO.get_instancia().atualizar(cliente)
                return

        admin = Cliente(
            0,
            "Administrador",
            "admin",
            "",
            Service.senha_gerar("admin")
        )

        ClienteDAO.get_instancia().inserir(admin)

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
            0,
            nome,
            email,
            fone,
            Service.senha_gerar(senha)
        )

        ClienteDAO.get_instancia().inserir(cliente)

    # CLIENTES

    @staticmethod
    def cliente_listar():
        return ClienteDAO.get_instancia().listar()

    @staticmethod
    def cliente_inserir(nome, email, fone, senha=""):
        if senha:
            senha = Service.senha_gerar(senha)

        cliente = Cliente(0, nome, email, fone, senha)
        ClienteDAO.get_instancia().inserir(cliente)

    @staticmethod
    def cliente_atualizar(id, nome, email, fone):
        antigo = ClienteDAO.get_instancia().listar_id(id)
        senha = antigo.get_senha() if antigo else ""

        cliente = Cliente(id, nome, email, fone, senha)
        ClienteDAO.get_instancia().atualizar(cliente)

    @staticmethod
    def cliente_excluir(id):
        cliente = Cliente(id, "", "", "")
        ClienteDAO.get_instancia().excluir(cliente)

    # CATEGORIAS

    @staticmethod
    def categoria_listar():
        return CategoriaDAO.get_instancia().listar()

    @staticmethod
    def categoria_inserir(descricao):
        categoria = Categoria(0, descricao)
        CategoriaDAO.get_instancia().inserir(categoria)

    @staticmethod
    def categoria_atualizar(id, descricao):
        categoria = Categoria(id, descricao)
        CategoriaDAO.get_instancia().atualizar(categoria)

    @staticmethod
    def categoria_excluir(id):
        categoria = Categoria(id, "")
        CategoriaDAO.get_instancia().excluir(categoria)

    # PRODUTOS

    @staticmethod
    def produto_listar():
        return ProdutoDAO.get_instancia().listar()

    @staticmethod
    def produto_listar_id(id):
        return ProdutoDAO.get_instancia().listar_id(id)

    @staticmethod
    def produto_inserir(descricao, preco, id_categoria):
        produto = Produto(0, descricao, preco, id_categoria)
        ProdutoDAO.get_instancia().inserir(produto)

    @staticmethod
    def produto_atualizar(id, descricao, preco, id_categoria):
        produto = Produto(id, descricao, preco, id_categoria)
        ProdutoDAO.get_instancia().atualizar(produto)

    @staticmethod
    def produto_excluir(id):
        produto = Produto(id, "", 0.0, 0)
        ProdutoDAO.get_instancia().excluir(produto)

    @staticmethod
    def produto_reajustar(percentual):
        dao = ProdutoDAO.get_instancia()
        fator = 1 + float(percentual) / 100

        for produto in dao.listar():
            novo_preco = max(0, produto.get_preco() * fator)
            produto.set_preco(novo_preco)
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
        vendas = VendaDAO.get_instancia().listar()

        return [
            venda for venda in vendas
            if venda.get_id_cliente() == id_cliente
        ]

    @staticmethod
    def comprar_carrinho(id_cliente, carrinho):
        if not carrinho:
            raise ValueError("O carrinho está vazio.")

        dao_produto = ProdutoDAO.get_instancia()
        itens = []
        total = 0

        for item in carrinho:
            produto = dao_produto.listar_id(item["id_produto"])
            quantidade = int(item["quantidade"])

            if produto is None:
                raise ValueError("Produto não encontrado.")

            if quantidade <= 0:
                raise ValueError("Quantidade inválida.")

            preco = produto.get_preco()

            itens.append((
                produto.get_id(),
                quantidade,
                preco
            ))

            total += preco * quantidade

        venda = Venda(
            0,
            id_cliente=id_cliente,
            total=total
        )

        VendaDAO.get_instancia().inserir(venda)

        for id_produto, quantidade, preco in itens:
            item_venda = VendaItem(
                0,
                venda.get_id(),
                id_produto,
                quantidade,
                preco
            )

            VendaItemDAO.get_instancia().inserir(item_venda)

        return venda