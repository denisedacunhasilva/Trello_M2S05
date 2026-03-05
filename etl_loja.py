from datetime import datetime
from pathlib import Path
import sqlite3
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"/ "raw"
ARQ_PRODUTOS = DATA_DIR / "produtos.csv"
ARQ_CLIENTES = DATA_DIR / "clientes.csv"

DATA_DIR_ALTERADOS = BASE_DIR / "data"/ "processed"
ARQ_PRODUTOS_ALTERADOS = DATA_DIR_ALTERADOS / "produtos.csv"
ARQ_CLIENTES_ALTERADOS = DATA_DIR_ALTERADOS / "clientes.csv"

ARQ_DB = BASE_DIR / "dw_loja.db"


def conectar_dw() -> sqlite3.Connection:
    """ [M2S05] Ex. 02 - Data Warehouse - Conectar a um banco de dados local """
    return sqlite3.connect(ARQ_DB)


def criar_dimensoes(conexao: sqlite3.Connection) -> None:
    """ [M2S05] Ex. 02 - Criar as tabelas de dimensões dim_produtos e dim_clientes"""
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS dim_produtos (
            id_produto INTEGER PRIMARY KEY,
            nome TEXT NOT NULL,
            preco REAL NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS dim_clientes (
            id_cliente INTEGER,
            nome TEXT NOT NULL,
            endereco TEXT NOT NULL,
            is_current BOOLEAN NOT NULL,
            dt_inicio TEXT NOT NULL
        )
    """)
    
    conexao.commit()


def criar_staging(conexao: sqlite3.Connection) -> None:
    """ [M2S05] Ex. 03 - Criar as tabelas de staging stg_produtos e stg_clientes"""
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS stg_produtos (
            id_produto INTEGER,
            nome TEXT,
            preco REAL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS stg_clientes (
            id_cliente INTEGER,
            nome TEXT,
            endereco TEXT,
            is_current INTEGER,
            data_inicio TEXT
        )
    """)

    conexao.commit()    


def carregar_staging(conexao: sqlite3.Connection) -> None:
    """ [M2S05] Ex. 03 - Carregar arquivos CSV para staging """
    if not ARQ_PRODUTOS.exists() or not ARQ_CLIENTES.exists():
        raise FileNotFoundError("Arquivos CSV não encontrados.")

    df_produtos = pd.read_csv(ARQ_PRODUTOS)
    df_clientes = pd.read_csv(ARQ_CLIENTES)

    df_produtos.to_sql("stg_produtos", conexao, if_exists="replace", index=False)
    df_clientes.to_sql("stg_clientes", conexao, if_exists="replace", index=False)


def executar_etl() -> None:
    # Usando try/finally para garantir que a conexão feche se algo falhar
    conexao = conectar_dw()
    try:
        criar_dimensoes(conexao)
        criar_staging(conexao)
        carregar_staging(conexao)
    finally:
        conexao.close()


if __name__ == "__main__":
    executar_etl()