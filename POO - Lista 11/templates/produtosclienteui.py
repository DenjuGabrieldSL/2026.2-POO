
import pandas as pd
import streamlit as st

from service import Service


class ProdutosClienteUI:

    @staticmethod
    def main():

        st.header("Produtos disponíveis")

        produtos = Service.produto_listar()
        categorias = Service.categoria_listar()

        nomes_categorias = {}

        for categoria in categorias:
            nomes_categorias[categoria.get_id()] = (
                categoria.get_descricao()
            )

        if len(produtos) == 0:
            st.info("Nenhum produto cadastrado.")
            return

        dados = []

        for produto in produtos:
            dados.append({
                "ID": produto.get_id(),
                "Produto": produto.get_descricao(),
                "Categoria": nomes_categorias.get(
                    produto.get_id_categoria(),
                    "Não informada"
                ),
                "Preço": f"R$ {produto.get_preco():.2f}",
                "Estoque": produto.get_estoque()
            })

        st.dataframe(
            pd.DataFrame(dados),
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Adicionar produto ao carrinho")

        opcoes = {}

        for produto in produtos:
            descricao = (
                f"{produto.get_id()} - "
                f"{produto.get_descricao()} "
                f"(R$ {produto.get_preco():.2f}) "
                f"(Estoque: {produto.get_estoque()})"
            )

            opcoes[descricao] = produto

        escolhido = st.selectbox(
            "Selecione o produto",
            list(opcoes.keys())
        )

        quantidade = st.number_input(
            "Quantidade",
            min_value=1,
            value=1,
            step=1
        )

        if st.button("Adicionar ao carrinho"):

            try:
                produto = opcoes[escolhido]

                if produto.get_estoque() <= 0:
                    raise ValueError(
                        "Este produto não possui estoque disponível."
                    )

                carrinho = st.session_state.carrinho
                encontrado = False

                for item in carrinho:
                    if item["id_produto"] == produto.get_id():
                        item["quantidade"] += int(quantidade)
                        encontrado = True
                        break

                if not encontrado:
                    carrinho.append({
                        "id_produto": produto.get_id(),
                        "quantidade": int(quantidade)
                    })

                usuario = st.session_state.usuario

                Service.carrinho_atualizar(
                    usuario.get_id(),
                    carrinho
                )

                st.success("Produto adicionado ao carrinho!")
                st.rerun()

            except ValueError as erro:
                st.error(str(erro))
