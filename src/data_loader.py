"""
Módulo para leitura e manipulação de dados.

Contém funções para carregar dados de arquivos Excel
e dividir DataFrames em lotes para processamento.
"""

import pandas as pd
from pathlib import Path


def carregar_ceps_excel(caminho_arquivo: str) -> pd.DataFrame:
    """
    Carrega um arquivo Excel contendo CEPs.

    Args:
        caminho_arquivo: Caminho para o arquivo Excel.

    Returns:
        DataFrame com os CEPs carregados.

    Raises:
        FileNotFoundError: Se o arquivo não existir.
        ValueError: Se o arquivo não contiver a coluna 'cep'.
    """
    caminho = Path(caminho_arquivo)

    if not caminho.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho_arquivo}")

    df = pd.read_excel(caminho)

    if "cep" not in df.columns:
        raise ValueError("O arquivo deve conter uma coluna 'cep'")

    return df


def dividir_dataframe(df: pd.DataFrame, batch_size: int):
    """
    Divide um DataFrame em pedaços (batches) menores.

    Args:
        df: O DataFrame original.
        batch_size: Quantidade de linhas por pedaço.

    Yields:
        Pedaços do DataFrame.
    """
    for i in range(0, len(df), batch_size):
        yield df.iloc[i:i + batch_size]
