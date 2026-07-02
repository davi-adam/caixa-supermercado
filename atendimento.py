from constantes import *
from service.produto_service import consultar_produto, vender_produto
from datetime import datetime
from tabulate import tabulate
import pandas as pd

def adicionar_item(itens_cliente, id_item):
    try:
        id_produto = int(input("Digite o id do produto: "))
        produto = consultar_produto(id_produto)
        quantidade = int(input(f"Digite a quantidade de {produto[1]}: "))
        if quantidade <= 0:
            print(MENSAGEM_QUANTIDADE_INVALIDA)
            return False, id_item
        vender_produto(id_produto, quantidade)
        preco_total = produto[3] * quantidade
        item = [id_item, produto[1], quantidade, produto[3], preco_total]
        itens_cliente.append(item)
        return True, id_item + 1
    except Exception as erro:
        print("Erro:", erro)
        return False, id_item
    
def calcular_total_cliente(itens_cliente):
    return sum(item[4] for item in itens_cliente)

def exibir_nota_fiscal(numero_cliente, itens_cliente, total_cliente):
    df = pd.DataFrame(
        itens_cliente,
        columns=["Item", "Produto", "Quant.", "Preço", "Total"]
    )
    agrupado = df.groupby(
        ["Produto", "Preço"],
        as_index=False
    ).agg({
        "Quant.": "sum",
        "Total": "sum"
    })
    agrupado.insert(0, "Item", range(1, len(agrupado) + 1))
    print(f"\nCliente {numero_cliente}")
    print(f"\nData:", datetime.now().strftime("%d/%m/%Y %H:%M"))
    print()
    print(tabulate(
        agrupado,
        headers="keys",
        tablefmt="simple",
        showindex=False
    ))
    print()
    print(f"Itens: {len(agrupado)}")
    print(f"Total: {total_cliente:.2f}")