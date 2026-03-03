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

## Como instalar e rodar

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/seu-usuario/seu-repositorio.git](https://github.com/seu-usuario/seu-repositorio.git)# Trello_M2S05
