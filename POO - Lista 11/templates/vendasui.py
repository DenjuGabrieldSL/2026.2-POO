import pandas as pd
import streamlit as st

from service import Service


class VendasUI:

    @staticmethod
    def main():

        st.header("Vendas realizadas")

        vendas = Service.venda_listar()

        clientes = {}

        for cliente in Service.cliente_listar():
            clientes[cliente.get_id()] = cliente

        if len(vendas) == 0:

            st.info("Nenhuma venda realizada.")
            return

        linhas = []

        for venda in vendas:

            cliente = clientes.get(
                venda.get_id_cliente()
            )

            if cliente:

                nome = cliente.get_nome()
                email = cliente.get_email()

            else:

                nome = "Cliente não encontrado"
                email = ""

            linhas.append({
                "Pedido": venda.get_id(),
                "Cliente": nome,
                "E-mail": email,
                "Data": venda.get_data(),
                "Total": f"R$ {venda.get_total():.2f}"
            })

        df = pd.DataFrame(linhas)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )