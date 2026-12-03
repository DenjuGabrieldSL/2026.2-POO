import pandas as pd
import streamlit as st

from service import Service


class ComprasUI:

    @staticmethod
    def main():

        st.header("Minhas compras")

        usuario = st.session_state.usuario

        vendas = Service.minhas_compras(
            usuario.get_id()
        )

        if len(vendas) == 0:

            st.info("Você ainda não realizou compras.")
            return

        itens = Service.venda_itens_listar()

        produtos = {}

        for produto in Service.produto_listar():
            produtos[produto.get_id()] = produto

        for venda in vendas:

            st.subheader(
                f"Pedido #{venda.get_id()} - {venda.get_data()}"
            )

            st.write(f"Total: R$ {venda.get_total():.2f}")

            linhas = []

            for item in itens:

                if item.get_id_venda() == venda.get_id():

                    produto = produtos.get(
                        item.get_id_produto()
                    )

                    if produto:
                        nome = produto.get_descricao()
                    else:
                        nome = f"Produto {item.get_id_produto()}"

                    linhas.append({
                        "Produto": nome,
                        "Quantidade": item.get_qtd(),
                        "Preço unitário": (
                            f"R$ {item.get_preco_unit():.2f}"
                        ),
                        "Subtotal": (
                            f"R$ {item.get_qtd() * item.get_preco_unit():.2f}"
                        )
                    })

            if linhas:

                df = pd.DataFrame(linhas)

                st.dataframe(
                    df,
                    use_container_width=True,
                    hide_index=True
                )

            st.divider()