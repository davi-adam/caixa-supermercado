from constantes import MENU_PRINCIPAL
from atendimento import adicionar_item, calcular_total_cliente, exibir_nota_fiscal
from caixa import exibir_fechamento
from scraping.scraping_produtos import gerar_csv_produtos
from service.cliente_service import obter_cliente, cadastrar_cliente
from repository.produto_repository import listar_produtos_sem_estoque
from carregar_dados import (carregar_produtos,carregar_clientes)

def main():
    gerar_csv_produtos()
    carregar_produtos()
    carregar_clientes()
    clientes = []
    numero_cliente = 0
    total_geral = 0
    while True:
        opcao = input(MENU_PRINCIPAL)
        if opcao == "1":
            numero_cliente += 1
            itens_cliente = []
            id_item = 1
            try:
                id_cliente = int(input("Digite o ID do cliente: "))
            except ValueError:
                print("ID inválido.")
                continue
            cliente = obter_cliente(id_cliente)
            if not cliente:
                nome = input("Cliente não encontrado. Digite o nome: ")
                cadastrar_cliente(id_cliente, nome)
            print(f"\nIniciando atendimento do cliente {numero_cliente}")
            while True:
                continuar = input("Adicionar item? (s/n) ").lower()
                if continuar == "s":
                    sucesso, novo_id_item = adicionar_item(itens_cliente, id_item)
                    if sucesso:
                        id_item = novo_id_item
                elif continuar == "n":
                    break
                else:
                    print("Opção inválida.")
            if itens_cliente:
                total_cliente = calcular_total_cliente(itens_cliente)
                exibir_nota_fiscal(numero_cliente, itens_cliente, total_cliente)
                clientes.append([f"Cliente {numero_cliente}", total_cliente])
                total_geral += total_cliente
        elif opcao == "2":
            exibir_fechamento(clientes, total_geral)
            produtos_sem_estoque = listar_produtos_sem_estoque()
            print("\nProdutos sem estoque:")
            if produtos_sem_estoque:
                for produto in produtos_sem_estoque:
                    print(produto[0])
            else:
                print("Todos os produtos em estoque.")
            print("="*30)
            break
        else:
            print("Opção inválida.")
if __name__ == "__main__":
    main()