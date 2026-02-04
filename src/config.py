"""
Configurações do projeto.

Este módulo centraliza todas as configurações e constantes utilizadas
no processo de geocodificação de CEPs.
"""

import os
from dotenv import load_dotenv

# Carrega variáveis de ambiente do arquivo .env
load_dotenv()

# API Keys
OPENCAGE_API_KEY = os.getenv("OPENCAGE_API_KEY", "")

# Configurações de processamento
BATCH_SIZE = 5  # Quantidade de CEPs por lote
SLEEP_TIME = 1  # Tempo de espera entre requisições (segundos)
REQUEST_TIMEOUT = 10  # Timeout para requisições HTTP (segundos)

# URLs das APIs
VIACEP_BASE_URL = "https://viacep.com.br/ws"
OPENCAGE_BASE_URL = "https://api.opencagedata.com/geocode/v1/json"

# Configurações de visualização
MAP_ZOOM = 10
MAP_HEIGHT = 600
MARKER_SIZE = 14
MARKER_COLOR = "#5900ad"
MARKER_OPACITY = 0.85
MAP_STYLE = "carto-positron"
