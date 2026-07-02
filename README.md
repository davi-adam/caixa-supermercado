# Sistema de Caixa de Supermercado

Projeto acadêmico desenvolvido durante o segundo semestre do curso, simulando o
sistema de caixa de um supermercado. O projeto foi construído de forma incremental
ao longo do semestre, incorporando os conceitos ensinados em cada etapa: acesso a
banco de dados, arquitetura em camadas, consumo de dados externos (web scraping) e
manipulação de dados com pandas.

## Funcionalidades

- Cadastro e consulta de clientes
- Cadastro, consulta e venda de produtos com controle de estoque
- Atendimento de cliente com múltiplos itens, gerando nota fiscal consolidada
- Fechamento de caixa com total de vendas e listagem de produtos sem estoque
- Carga inicial de produtos via scraping de uma página web
- Carga inicial de clientes a partir de um arquivo JSON

## Arquitetura

O projeto segue uma separação em camadas, aplicando os princípios de Clean Code
e Single Responsibility Principle (SRP):

```
mercado/
├── main.py                  # Ponto de entrada, orquestra o fluxo do sistema
├── database.py               # Configuração da engine SQLAlchemy
├── constantes.py              # Mensagens, caminhos e textos fixos do sistema
├── models.py                  # Definição ORM (SQLAlchemy) das entidades
├── caixa.py                   # Exibição do fechamento de caixa
├── atendimento.py             # Lógica de atendimento e nota fiscal
├── carregar_dados.py          # Carga inicial de produtos e clientes no banco
├── repository/                # Camada de acesso a dados (SQL puro)
│   ├── cliente_repository.py
│   └── produto_repository.py
├── service/                   # Camada de regras de negócio
│   ├── cliente_service.py
│   └── produto_service.py
├── scraping/                  # Coleta de dados externos
│   └── scraping_produtos.py
├── Dados/                      # Banco de dados e arquivos de carga inicial
│   ├── mercado.db
│   ├── produtos.csv
│   ├── clientes.json
│   └── criar_banco.sql
├── requirements.txt
└── .gitignore
```

**Fluxo de dependência:** `main.py` → `service` → `repository` → banco de dados.
A camada `service` nunca acessa o banco diretamente; toda consulta/alteração passa
pela camada `repository`, que centraliza as queries SQL.

## Tecnologias utilizadas

- **Python 3**
- **SQLAlchemy** — acesso ao banco de dados SQLite via SQL parametrizado
- **SQLite** — banco de dados relacional
- **pandas** — carga de dados (CSV/JSON) e consolidação da nota fiscal
- **requests + BeautifulSoup** — web scraping de produtos
- **tabulate** — formatação de tabelas no terminal

## Como executar

1. Clone o repositório:
```bash
git clone <url-do-repositorio>
cd mercado
```

2. Crie um ambiente virtual e instale as dependências:
```bash
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Linux/Mac
pip install -r requirements.txt
```

3. Execute o sistema:
```bash
python main.py
```

Na primeira execução, o sistema busca produtos via scraping, gera o CSV e carrega
produtos e clientes no banco `Dados/mercado.db` automaticamente.

## Sobre o `models.py`

O arquivo `models.py` contém a definição das entidades `Produto` e `Cliente` usando
o ORM do SQLAlchemy (`declarative_base`). Ele foi criado em uma etapa do semestre
em que o ORM foi apresentado como conteúdo, mas a versão final do projeto optou por
manter o acesso ao banco via SQL parametrizado (`text()`) na camada `repository`,
por já estar consolidado e testado. O arquivo foi mantido no repositório como
registro do conteúdo estudado e como possível ponto de evolução futura do projeto.

## Possíveis melhorias futuras

- Migrar as queries dos repositories para o SQLAlchemy ORM, aproveitando as classes
  já definidas em `models.py`.
- Substituir o acesso a colunas por índice de tupla (ex: `produto[1]`) por acesso
  nomeado, usando `.mappings()` do SQLAlchemy, tornando o código mais legível e
  menos suscetível a erros caso a ordem das colunas mude no banco.
- Adicionar testes automatizados para as camadas `service` e `repository`.
- Tratar exceções de forma mais específica em vez de `except Exception` genérico.