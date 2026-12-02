
import streamlit as st

from service import Service

from templates.loginui import LoginUI
from templates.cadastrocontaui import CadastroContaUI

from templates.manterclienteui import ManterClienteUI
from templates.mantercategoriaui import ManterCategoriaUI
from templates.manterprodutoui import ManterProdutoUI
from templates.reajustarprodutoui import ReajustarProdutoUI

from templates.produtosclienteui import ProdutosClienteUI
from templates.carrinhoui import CarrinhoUI
from templates.comprasui import ComprasUI
from templates.vendasui import VendasUI


def main():

    st.set_page_config(
        page_title="Sistema de Comércio Eletrônico",
        page_icon="🛒",
        layout="wide"
    )

    Service.garantir_admin()

    if "usuario" not in st.session_state:
        st.session_state.usuario = None

    if "carrinho" not in st.session_state:
        st.session_state.carrinho = []

    st.title("Sistema de Comércio Eletrônico")

    # VISITANTE

    if st.session_state.usuario is None:

        opcao = st.radio(
            "Acesso",
            ["Entrar no sistema", "Abrir conta"],
            horizontal=True
        )

        if opcao == "Entrar no sistema":
            LoginUI.main()
        else:
            CadastroContaUI.main()

        return

    # USUÁRIO AUTENTICADO

    usuario = st.session_state.usuario
    id_usuario = usuario.get_id()

    admin = usuario.get_email().lower() == "admin"

    # Mantém o carrinho sincronizado com o Service.
    if not admin:
        Service.carrinho_atualizar(
            id_usuario,
            st.session_state.carrinho
        )

    st.sidebar.title("Menu")
    st.sidebar.write("Usuário:", usuario.get_nome())

    if admin:

        st.sidebar.write("Perfil: Administrador")

        paginas = [
            "Clientes",
            "Categorias",
            "Produtos",
            "Reajustar Preços",
            "Listar vendas"
        ]

    else:

        st.sidebar.write("Perfil: Cliente")

        paginas = [
            "Listar produtos",
            "Meu carrinho",
            "Minhas compras"
        ]

    pagina = st.sidebar.radio("Navegação", paginas)

    if st.sidebar.button("Sair do sistema"):

        st.session_state.usuario = None
        st.session_state.carrinho = []

        st.rerun()

    # PÁGINAS DO ADMINISTRADOR

    if admin:

        if pagina == "Clientes":
            ManterClienteUI.main()

        elif pagina == "Categorias":
            ManterCategoriaUI.main()

        elif pagina == "Produtos":
            ManterProdutoUI.main()

        elif pagina == "Reajustar Preços":
            ReajustarProdutoUI.main()

        elif pagina == "Listar vendas":
            VendasUI.main()

    # PÁGINAS DO CLIENTE

    else:

        if pagina == "Listar produtos":
            ProdutosClienteUI.main()

        elif pagina == "Meu carrinho":
            CarrinhoUI.main()

        elif pagina == "Minhas compras":
            ComprasUI.main()


if __name__ == "__main__":
    main()
