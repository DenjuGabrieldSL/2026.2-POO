import time
import pandas as pd
import streamlit as st

from service import Service


class ManterClienteUI:

    @staticmethod
    def main():

        st.header("Cadastro de Clientes")

        tab1, tab2, tab3, tab4 = st.tabs([
            "Listar", "Inserir", "Atualizar", "Excluir"
        ])

        with tab1:
            ManterClienteUI.listar()

        with tab2:
            ManterClienteUI.inserir()

        with tab3:
            ManterClienteUI.atualizar()

        with tab4:
            ManterClienteUI.excluir()

    @staticmethod
    def listar():

        clientes = Service.cliente_listar()

        if len(clientes) == 0:
            st.write("Nenhum cliente cadastrado")

        else:
            dados = []

            for cliente in clientes:
                dados.append({
                    "ID": cliente.get_id(),
                    "Nome": cliente.get_nome(),
                    "E-mail": cliente.get_email(),
                    "Telefone": cliente.get_fone()
                })

            st.dataframe(pd.DataFrame(dados))

    @staticmethod
    def inserir():

        nome = st.text_input("Nome", key="inserir_cliente_nome")
        email = st.text_input("E-mail", key="inserir_cliente_email")
        fone = st.text_input("Telefone", key="inserir_cliente_fone")
        senha = st.text_input(
            "Senha",
            type="password",
            key="inserir_cliente_senha"
        )

        if st.button("Inserir", key="inserir_cliente_btn"):

            try:
                if not nome.strip() or not email.strip() or not senha:
                    st.error("Preencha nome, e-mail e senha.")
                    return

                if email.strip().lower() == "admin":
                    st.error("E-mail reservado ao administrador.")
                    return

                Service.conta_abrir(nome, email, fone, senha)

                st.success("Cliente inserido com sucesso!")
                time.sleep(1)
                st.rerun()

            except ValueError as erro:
                st.error(str(erro))

    @staticmethod
    def atualizar():

        clientes = [
            c for c in Service.cliente_listar()
            if c.get_email().lower() != "admin"
        ]

        if len(clientes) == 0:
            st.write("Nenhum cliente cadastrado")

        else:

            op = st.selectbox(
                "Atualização de Clientes",
                clientes,
                key="atualizar_cliente_sel"
            )

            nome = st.text_input(
                "Novo nome",
                op.get_nome(),
                key="atualizar_cliente_nome"
            )

            email = st.text_input(
                "Novo e-mail",
                op.get_email(),
                key="atualizar_cliente_email"
            )

            fone = st.text_input(
                "Novo telefone",
                op.get_fone(),
                key="atualizar_cliente_fone"
            )

            if st.button("Atualizar", key="atualizar_cliente_btn"):

                Service.cliente_atualizar(
                    op.get_id(), nome, email, fone
                )

                st.success("Cliente atualizado com sucesso!")
                st.rerun()

    @staticmethod
    def excluir():

        clientes = [
            c for c in Service.cliente_listar()
            if c.get_email().lower() != "admin"
        ]

        if len(clientes) == 0:
            st.write("Nenhum cliente cadastrado")

        else:

            op = st.selectbox(
                "Exclusão de Clientes",
                clientes,
                key="excluir_cliente_sel"
            )

            if st.button("Excluir", key="excluir_cliente_btn"):

                Service.cliente_excluir(op.get_id())

                st.success("Cliente excluído com sucesso!")
                st.rerun()