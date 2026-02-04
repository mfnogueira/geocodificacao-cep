"""
Lógica de geocodificação.

Contém funções para processar lotes de CEPs e realizar
a geocodificação em massa com controle de rate limit.
"""

import time
import pandas as pd

from .config import BATCH_SIZE, SLEEP_TIME
from .data_loader import dividir_dataframe
from .api_clients import converter_cep_para_coordenadas


def processar_lote_ceps(df_batch: pd.DataFrame, sleep_time: int = SLEEP_TIME) -> pd.DataFrame:
    """
    Processa um lote de CEPs, realizando a geocodificação de cada um.

    Args:
        df_batch: DataFrame contendo uma coluna 'cep'.
        sleep_time: Tempo de espera entre requisições (segundos).

    Returns:
        DataFrame com colunas: cep, latitude, longitude,
        logradouro, bairro, cidade, estado.
    """
    resultados = []

    for cep in df_batch["cep"]:
        info = converter_cep_para_coordenadas(cep)

        if info is None:
            info = {
                "cep": cep,
                "latitude": None,
                "longitude": None,
                "logradouro": None,
                "bairro": None,
                "cidade": None,
                "estado": None
            }

        resultados.append(info)
        time.sleep(sleep_time)

    return pd.DataFrame(resultados)


def geocodificar_dataframe(
    df: pd.DataFrame,
    batch_size: int = BATCH_SIZE,
    sleep_time: int = SLEEP_TIME,
    verbose: bool = True
) -> pd.DataFrame:
    """
    Processa todo o DataFrame em lotes, geocodificando todos os CEPs.

    Args:
        df: DataFrame contendo uma coluna 'cep'.
        batch_size: Quantidade de CEPs por lote.
        sleep_time: Tempo de espera entre requisições.
        verbose: Se True, exibe progresso do processamento.

    Returns:
        DataFrame com colunas: cep, latitude, longitude,
        logradouro, bairro, cidade, estado.
    """
    resultados = []
    total_batches = (len(df) + batch_size - 1) // batch_size

    for i, batch in enumerate(dividir_dataframe(df, batch_size), start=1):
        if verbose:
            print(f"Processando lote {i}/{total_batches}")

        df_geo = processar_lote_ceps(batch, sleep_time=sleep_time)
        resultados.append(df_geo)

    return pd.concat(resultados, ignore_index=True)
