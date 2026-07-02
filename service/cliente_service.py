from repository.cliente_repository import (buscar_cliente, inserir_cliente)

def obter_cliente(id_cliente):
    if id_cliente <= 0:
        raise ValueError("ID inválido.")
    return buscar_cliente(id_cliente)

def cadastrar_cliente(id_cliente, nome):
    if not nome or len(nome.strip()) == 0:
        raise ValueError("Nome inválido.")
    inserir_cliente(id_cliente, nome)