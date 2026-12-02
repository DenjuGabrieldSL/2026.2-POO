import streamlit as st
from service import Service


class CadastroContaUI:

    @staticmethod
    def main():

        st.header("Abrir conta de cliente")

        with st.form("form_cadastro_conta"):

            nome = st.text_input("Nome")
            email = st.text_input("E-mail")
            fone = st.text_input("Telefone")

            senha = st.text_input("Senha", type="password")
            confirmar = st.text_input(
                "Confirme a senha",
                type="password"
            )

            enviar = st.form_submit_button("Criar conta")

        if enviar:

            if senha != confirmar:

                st.error("As senhas não coincidem.")

            else:

                try:

                    Service.conta_abrir(
                        nome,
                        email,
                        fone,
                        senha
                    )

                    st.success(
                        "Conta criada com sucesso! Agora entre no sistema."
                    )

                except ValueError as erro:

                    st.error(str(erro))