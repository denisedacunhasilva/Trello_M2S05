from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"/ "raw"
ARQ_PRODUTOS = DATA_DIR / "produtos.csv"
ARQ_CLIENTES = DATA_DIR / "clientes.csv"

DATA_DIR_ALTERADOS = BASE_DIR / "data"/ "processed"
ARQ_PRODUTOS_ALTERADOS = DATA_DIR_ALTERADOS / "produtos.csv"
ARQ_CLIENTES_ALTERADOS = DATA_DIR_ALTERADOS / "clientes.csv"


def garantir_pasta_dados() -> None:
    """Garante que a pasta de dados exista."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    DATA_DIR_ALTERADOS.mkdir(parents=True, exist_ok=True)

def gerar_dados_iniciais() -> None:
    """Parte 1 - cria os CSVs iniciais com 3 produtos e 3 clientes."""
    garantir_pasta_dados()

    produtos = pd.DataFrame(
        [
            {"id_produto": 1, "nome": "Beleza", "preco": 769.0},
            {"id_produto": 2, "nome": "Python Para Análise de Dados: Tratamento de Dados com Pandas, NumPy & Jupyter", "preco": 125.06},
            {"id_produto": 3, "nome": "O andar do bêbado: Como o acaso determina nossas vidas", "preco": 38.68},
        ]
    )

    clientes = pd.DataFrame(
        [
            {"id_cliente": 1, "nome": "Clóvis de Barros", "enedereco": "Rua 9 de Março, 638 "},
            {"id_cliente": 2, "nome": "Mário Sérgio Cortella", "enedereco": "Rua XV de Novembro, 3950 "},
            {"id_cliente": 3, "nome": "Leandro Karnal", "enedereco": "Rua Urussanga, 138 "},
        ]
    )

    produtos.to_csv(ARQ_PRODUTOS, index=False)
    clientes.to_csv(ARQ_CLIENTES, index=False)

    print(f"Dados iniciais gerados em: {ARQ_PRODUTOS} e {ARQ_CLIENTES}")

def alterar_dados() -> None:
    """Parte 2 - altera preço de produto, muda endereçlo e acrescenta cliente."""
    garantir_pasta_dados()

    if not ARQ_PRODUTOS.exists() or not ARQ_CLIENTES.exists():
        raise FileNotFoundError(
            "Os arquivos CSV não existem. Execute gerar_dados_iniciais() primeiro."
        )
        
    produtos = pd.read_csv(ARQ_PRODUTOS)
    clientes = pd.read_csv(ARQ_CLIENTES)

    produtos.loc[produtos["id_produto"] == 1, "preco"] = 650.90

    clientes.loc[clientes["id_cliente"] == 2, "endereco"] = "Avenida Getúlio Vargas, 735"

    novo_cliente = pd.DataFrame(
        [{"id_cliente": 4, "nome": "Viviane Mosé", "endereco": "Rua das Flores, 450"}]
    )
    clientes = pd.concat([clientes, novo_cliente], ignore_index=True)
    clientes = clientes.drop_duplicates(subset=["id_cliente"], keep="last")

    produtos.to_csv(ARQ_PRODUTOS_ALTERADOS, index=False)
    clientes.to_csv(ARQ_CLIENTES_ALTERADOS, index=False)

    print("Mudanças aplicadas com sucesso.")


if __name__ == "__main__":
    # Primeiro criamos os arquivos
    gerar_dados_iniciais() 
    
    # Depois que eles existem, nós alteramos
    alterar_dados()