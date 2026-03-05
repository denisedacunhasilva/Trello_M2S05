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

### [M2S05] Ex. 04 - Mudança de dados com SCD Tipo 2 
Arquivo: `etl_loja.py`

- Quando um cliente mudar de endereço, o endereço anterio não pode ser apagado. Desta forma será utilizado o SCD - Tipo 2 - para manter o histórico do cliente.

- Requisitos:

- Identificar quais clientes da stg_clientes tiveram o endereço alterado em comparação com a dim_clientes onde is_current = True.

- Para os clientes que mudaram: fazer um UPDATE na dim_clientes, alterando a coluna is_current para False (isso "fecha" o registro antigo).

Pegue os dados novos desses clientes e faça um INSERT na dim_clientes, com o novo endereço e is_current = True.
## Como instalar e rodar


### [M2S05] Ex. 04 - Mudança de dados com SCD Tipo 1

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
