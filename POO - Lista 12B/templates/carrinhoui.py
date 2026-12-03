
import streamlit as st

from service import Service


class CarrinhoUI:

    @staticmethod
    def main():

        st.header("Meu carrinho")

        carrinho = st.session_state.carrinho
        usuario = st.session_state.usuario

        if len(carrinho) == 0:
            st.info("Seu carrinho está vazio.")
            return

        total = 0

        for item in carrinho:

            produto = Service.produto_listar_id(
                item["id_produto"]
            )

            if produto is None:
                continue

            subtotal = produto.get_preco() * item["quantidade"]
            total += subtotal

            col1, col2, col3 = st.columns([4, 1, 2])

            col1.write(produto.get_descricao())
            col2.write(f"x {item['quantidade']}")
            col3.write(f"R$ {subtotal:.2f}")

        st.divider()
        st.subheader(f"Total: R$ {total:.2f}")

        if st.button("Esvaziar carrinho"):

            st.session_state.carrinho = []

            Service.carrinho_atualizar(
                usuario.get_id(),
                []
            )

            st.rerun()

        if st.button("Confirmar compra", type="primary"):

            try:
                venda = Service.comprar_carrinho(
                    usuario.get_id(),
                    carrinho
                )

                st.session_state.carrinho = []

                Service.carrinho_atualizar(
                    usuario.get_id(),
                    []
                )

                st.success(
                    f"Compra realizada! Pedido número {venda.get_id()}."
                )

                st.rerun()

            except ValueError as erro:
                st.error(str(erro))
