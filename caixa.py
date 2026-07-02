from datetime import datetime
from tabulate import tabulate

def exibir_fechamento(clientes, total_geral):
    print("\n" + "="*30)
    print(f"\nFechamento do caixa")
    print("Data:", datetime.now().strftime("%d/%m/%Y %H:%M"))
    print()
    if clientes:
        headers = ["Cliente", "Total"]
        print(tabulate(clientes, headers=headers, tablefmt="simple"))
        print()
    print(f"Total de vendas: {total_geral:.2f}")