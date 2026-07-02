import requests
from bs4 import BeautifulSoup
import csv

URL = "https://pedrovncs.github.io/lindosprecos/produtos.html"

def gerar_csv_produtos():
    try:
        response = requests.get(URL, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        produtos = []
        itens = soup.select(".product-item")
        for item in itens:
            nome_tag = item.select_one(".card-title")
            preco_tag = item.select_one(".card-price")
            qtd_tag = item.select_one("p[data-qtd]")
            if not nome_tag or not preco_tag or not qtd_tag:
                continue
            nome = nome_tag.text.strip()
            preco_texto = (
                preco_tag.text
                .replace("Valor:", "")
                .replace("R$", "")
                .replace("\xa0", "")
                .strip()
            )
            preco = float(preco_texto.replace(",", "."))
            quantidade = int(qtd_tag.get("data-qtd"))
            produtos.append([nome, quantidade, preco])
        with open("Dados/produtos.csv", "w", newline="", encoding="utf-8") as arquivo:
            writer = csv.writer(arquivo)
            writer.writerow(["nome", "quantidade", "preco"])
            writer.writerows(produtos)
        return True
    except Exception as erro:
        print(f"Erro ao gerar CSV: {erro}")
        return False