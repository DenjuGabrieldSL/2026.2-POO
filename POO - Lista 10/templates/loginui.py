import streamlit as st
from service import Service


class LoginUI:

    @staticmethod
    def main():

        st.header("Entrar no sistema")

        with st.form("form_login"):

            email = st.text_input("E-mail")
            senha = st.text_input("Senha", type="password")

            enviar = st.form_submit_button("Entrar")

        if enviar:

            usuario = Service.autenticar(email, senha)

            if usuario:

                st.session_state.usuario = usuario
                st.session_state.carrinho = []

                st.success("Login realizado com sucesso!")
                st.rerun()

            else:

                st.error("E-mail ou senha incorretos.")

        st.caption("Administrador: e-mail admin | senha admin")