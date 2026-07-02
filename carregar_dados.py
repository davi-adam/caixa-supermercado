import pandas as pd
from sqlalchemy import create_engine
from constantes import CAMINHO_BANCO, CAMINHO_CSV, CAMINHO_CLIENTES_JSON
from repository.cliente_repository import (buscar_cliente,inserir_cliente)
from database import engine

def carregar_produtos():
    try:
        df = pd.read_csv(CAMINHO_CSV)
        produtos_banco = pd.read_sql("SELECT * FROM produtos",engine)
        if produtos_banco.empty:
            df.to_sql("produtos",engine,if_exists="append",index=False)
        return True
    except Exception as erro:
        print( f"Erro ao carregar produtos: {erro}")
        return False

def carregar_clientes():
    try:
        df = pd.read_json(CAMINHO_CLIENTES_JSON)
        for _, row in df.iterrows():
            cliente = buscar_cliente(row["id"])
            if not cliente:
                inserir_cliente(row["id"],row["nome"])
        return True
    except Exception as erro:
        print(f"Erro ao carregar clientes: {erro}")
        return False