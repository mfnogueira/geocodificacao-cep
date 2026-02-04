"""
Clientes para APIs externas.

Contém funções para consultar as APIs ViaCEP e OpenCage
para obter informações de endereço e coordenadas geográficas.
"""

import time
import requests
from typing import Optional

from .config import (
    OPENCAGE_API_KEY,
    VIACEP_BASE_URL,
    OPENCAGE_BASE_URL,
    REQUEST_TIMEOUT,
    SLEEP_TIME
)


def consultar_viacep(cep: str) -> Optional[dict]:
    """
    Consulta o serviço ViaCEP para obter dados de endereço a partir de um CEP.

    Args:
        cep: O CEP a ser consultado (com ou sem hífen).

    Returns:
        Dicionário com logradouro, bairro, cidade, estado e cep,
        ou None se ocorrer erro.
    """
    cep_limpo = cep.replace("-", "")
    url = f"{VIACEP_BASE_URL}/{cep_limpo}/json/"

    try:
        response = requests.get(url, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        data = response.json()

        if "erro" in data:
            return None

        return {
            "logradouro": data.get("logradouro"),
            "bairro": data.get("bairro"),
            "cidade": data.get("localidade"),
            "estado": data.get("uf"),
            "cep": data.get("cep")
        }
    except requests.RequestException:
        return None


def consultar_opencage(endereco: dict) -> Optional[dict]:
    """
    Consulta a API OpenCage para obter coordenadas geográficas.

    Args:
        endereco: Dicionário com dados do endereço (cep, logradouro,
                  bairro, cidade, estado).

    Returns:
        Dicionário com latitude e longitude, ou None se falhar.
    """
    if not OPENCAGE_API_KEY:
        raise ValueError(
            "OPENCAGE_API_KEY não configurada. "
            "Defina a variável no arquivo .env"
        )

    queries = [
        f"{endereco['cep']}, {endereco['cidade']}, {endereco['estado']}, Brasil",
        f"{endereco['logradouro']}, {endereco['bairro']}, {endereco['cidade']}, {endereco['estado']}, Brasil"
    ]

    for query in queries:
        params = {
            "q": query,
            "key": OPENCAGE_API_KEY,
            "language": "pt",
            "limit": 1,
            "no_annotations": 1
        }

        try:
            response = requests.get(
                OPENCAGE_BASE_URL,
                params=params,
                timeout=REQUEST_TIMEOUT
            )
            response.raise_for_status()
            data = response.json()

            if not data.get("results"):
                continue

            result = data["results"][0]
            components = result.get("components", {})

            # Valida se a cidade corresponde
            if components.get("city") != endereco["cidade"]:
                continue

            time.sleep(SLEEP_TIME)

            return {
                "latitude": result["geometry"]["lat"],
                "longitude": result["geometry"]["lng"]
            }

        except requests.RequestException:
            continue

    return None


def converter_cep_para_coordenadas(cep: str) -> Optional[dict]:
    """
    Obtém informações geográficas completas a partir de um CEP.

    Combina as APIs ViaCEP (endereço) e OpenCage (coordenadas).

    Args:
        cep: O CEP a ser geocodificado.

    Returns:
        Dicionário com cep, latitude, longitude, logradouro,
        bairro, cidade e estado, ou None se falhar.
    """
    endereco = consultar_viacep(cep)
    if not endereco:
        return None

    coordenadas = consultar_opencage(endereco)
    if not coordenadas:
        return None

    return {
        "cep": cep,
        "latitude": coordenadas["latitude"],
        "longitude": coordenadas["longitude"],
        "logradouro": endereco["logradouro"],
        "bairro": endereco["bairro"],
        "cidade": endereco["cidade"],
        "estado": endereco["estado"]
    }
