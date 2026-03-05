# Gerador de Dados

## Créditos
Exercício desenvolvido como parte prática da disciplina de **ETL avançado**, ministrada pelo prof. **André Santana Nunes** no curso de **DEVinHouse [Clamed] V4 - Módulo 2 - Semana 05/SENAI**.

## Tecnologias Utilizadas

- **Python 3.13.9**: https://www.python.org/ - Linguagem base
- **Pandas**: https://pandas.pydata.org/ - leitura e escrita de arquivo CSV e carga stagging (`to_sql`)

## Estrutura

- `gerador_dados.py`: gera os CSVs e aplica mudanças simuladas

## Delimitação por partes

### Exercício [M2S05] Ex. 01 - Gerador de Dados
Arquivo: `gerador_dados.py`

- Função `gerar_dados_iniciais()` cria os arquivos na pasta \data\raw:
  - `produtos.csv` com 3 produtos
  - `clientes.csv` com 3 clientes
- Função `gerar_mudancas()` cria os arquivos na pasta \data\processed:
  - altera preço de um produto
  - altera endereço de um cliente
  - adiciona um novo cliente


### [M2S05] Ex. 02 - Data Warehouse
Arquivo: `etl_loja.py`

- Conexão com `dw_loja.db`
- Criação das dimensões:
  - `dim_produtos(id_produto, nome, preco)`
  - `dim_clientes(id_cliente, nome, endereco, is_current, dt_inicio)`

### [M2S05] Ex. 03 - Tabela de Stagging
Arquivo: `etl_loja.py`

- Criação tabelas staging:
  - `stg_produtos(id_produto, nome, preco)`
  - `stg_clientes(id_cliente, nome, endereco, is_current, dt_inicio)`
- Leitura de CSV com Pandas
- Escrita em tabelas temporárias SQLite:
  - `stg_produtos`
  - `stg_clientes`

## Como instalar e rodar

1. **Clone o repositório:**
   ```bash
<<<<<<< HEAD
   git clone [https://github.com/seu-usuario/seu-repositorio.git](https://github.com/seu-usuario/seu-repositorio.git)

2. **Criar um ambiente virtual limpo:**
  No terminal da pasta do projeto:

  Windows: python -m venv venv

  Mac/Linux: python3 -m venv venv

3. **Ativar o Ambiente:**
  Windows: .\venv\Scripts\activate

  Mac/Linux: source venv/bin/activate
  (Você saberá que deu certo porque aparecerá um (venv) antes do caminho no terminal).

4. **Instalar as dependências via Pip**
  Agora, use o comando que lê o arquivo e instala tudo de uma vez:

  Bash
  pip install -r requirements.txt
  O que o -r faz? Ele diz ao pip para ler o arquivo ("read") em vez de procurar um nome de pacote específico.
=======
   git clone [https://github.com/seu-usuario/seu-repositorio.git](https://github.com/seu-usuario/seu-repositorio.git)# Trello_M2S05
>>>>>>> 0155268df8fcc4c0496b43c40e729f5aac66fb95
