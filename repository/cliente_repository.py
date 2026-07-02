from sqlalchemy import text
from database import engine

def buscar_cliente(id_cliente):
    with engine.connect() as conn:
        result = conn.execute(text("SELECT * FROM clientes WHERE id = :id"), {"id": id_cliente})
        return result.fetchone()
    
def inserir_cliente(id_cliente, nome):
    with engine.begin() as conn:
        conn.execute(text("INSERT INTO clientes (id, nome) VALUES (:id, :nome)"), {"id": id_cliente, "nome": nome})