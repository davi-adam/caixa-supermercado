from repository.produto_repository import (buscar_produto_por_id, atualizar_estoque, inserir_produto, deletar_produto)

def consultar_produto(id_produto):
    if id_produto <= 0:
        raise ValueError("ID inválido.")
    produto = buscar_produto_por_id(id_produto)
    if produto is None:
        raise ValueError("Produto não encontrado.")
    return produto

def vender_produto(id_produto, quantidade):
    if quantidade <= 0:
        raise ValueError("Quantidade inválida.")
    produto = consultar_produto(id_produto)
    estoque_atual = produto[2]
    if quantidade > estoque_atual:
        raise ValueError("Estoque insuficiente.")
    novo_estoque = estoque_atual - quantidade
    atualizar_estoque(id_produto, novo_estoque)
    return produto

def cadastrar_produto(nome, quantidade, preco):
    if quantidade < 0:
        raise ValueError("Quantidade inválida.")
    if preco <= 0:
        raise ValueError("Preço inválido.")
    inserir_produto(nome, quantidade, preco)

def remover_produto(id_produto):
    consultar_produto(id_produto)
    deletar_produto(id_produto)