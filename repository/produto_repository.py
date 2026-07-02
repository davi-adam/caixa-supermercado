from sqlalchemy import text
from database import engine

def listar_produtos():
    with engine.connect() as conn:
        result = conn.execute(text("SELECT * FROM produtos"))
        return result.fetchall()

def buscar_produto_por_id(id_produto):
    with engine.connect() as conn:
        result = conn.execute(text("SELECT * FROM produtos WHERE id = :id"), {"id": id_produto})
        return result.fetchone()

def atualizar_estoque(id_produto, nova_quantidade):
    with engine.begin() as conn:
        conn.execute(text("UPDATE produtos SET quantidade = :quantidade WHERE id = :id"), {"quantidade": nova_quantidade, "id": id_produto})

def inserir_produto(nome, quantidade, preco):
    with engine.begin() as conn:
        conn.execute(text("INSERT INTO produtos(nome, quantidade, preco) VALUES (:nome, :quantidade, :preco)"), {"nome": nome, "quantidade": quantidade, "preco": preco})

def deletar_produto(id_produto):
    with engine.begin() as conn:
        conn.execute(text("DELETE FROM produtos WHERE id = :id"), {"id": id_produto})

def listar_produtos_sem_estoque():
    with engine.connect() as conn:
        result = conn.execute(text("SELECT nome FROM produtos WHERE quantidade <= 0"))
        return result.fetchall()