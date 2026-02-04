# Geocodificacao CEP

Transforma CEP em endereco, latitude e longitude. Util para otimizacao de rotas, campanhas de marketing segmentadas por regiao e analises espaciais.

## Estrutura do Projeto

```
.
├── src/                    # Codigo fonte Python
│   ├── config.py           # Configuracoes e constantes
│   ├── data_loader.py      # Leitura de dados Excel
│   ├── api_clients.py      # Clientes APIs (ViaCEP, OpenCage)
│   ├── geocoding.py        # Logica de geocodificacao
│   ├── visualization.py    # Geracao de mapas
│   └── main.py             # Script principal
├── data/
│   ├── input/              # Dados de entrada (Excel com CEPs)
│   └── output/             # Dados processados
├── outputs/
│   └── maps/               # Mapas HTML gerados
├── tests/                  # Testes unitarios
├── Notebook/               # Notebook original (referencia historica)
├── requirements.txt        # Dependencias
├── .env.example            # Template de variaveis de ambiente
└── .gitignore
```

## Instalacao

1. Clone o repositorio:
```bash
git clone https://github.com/mfnogueira/geocodificacao-cep.git
cd geocodificacao-cep
```

2. Crie um ambiente virtual (opcional):
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
```

3. Instale as dependencias:
```bash
pip install -r requirements.txt
```

4. Configure a API key:
```bash
cp .env.example .env
# Edite o arquivo .env e adicione sua chave OpenCage
```

Obtenha sua chave gratuita em: https://opencagedata.com/api

## Como Usar

### Executar o fluxo completo

```bash
python -m src.main
```

O script ira:
1. Ler o arquivo `data/input/ceps_sp_completos.xlsx`
2. Geocodificar todos os CEPs
3. Salvar resultados em `data/output/ceps_geocodificados.xlsx`
4. Gerar mapa interativo em `outputs/maps/mapa_ceps.html`

### Usar como biblioteca

```python
from src.data_loader import carregar_ceps_excel
from src.geocoding import geocodificar_dataframe
from src.visualization import criar_mapa_interativo, salvar_mapa_html

# Carregar dados
df = carregar_ceps_excel("data/input/ceps_sp_completos.xlsx")

# Geocodificar
df_geo = geocodificar_dataframe(df, batch_size=5, sleep_time=1)

# Gerar mapa
fig = criar_mapa_interativo(df_geo, titulo="Meus CEPs")
salvar_mapa_html(fig, "meu_mapa.html")
```

## Fluxo de Processamento

1. Leitura da planilha Excel com CEPs
2. Divisao em lotes para respeitar rate limits
3. Consulta ao ViaCEP para obter endereco (rua, bairro, cidade)
4. Consulta ao OpenCage para obter coordenadas (latitude, longitude)
5. Combinacao dos resultados em um DataFrame final
6. Geracao de mapas interativos (Plotly) ou estaticos (Matplotlib)

## Sobre a Pasta Notebook/

A pasta `Notebook/` contem o notebook Jupyter original do projeto (`Transformar_CEP_em_Info_Geo_v1.0.ipynb`).

**Motivo da manutencao:** Este notebook foi mantido para referencia historica e documentacao do desenvolvimento inicial do projeto. Todo o codigo foi refatorado e modularizado nos arquivos Python em `src/`, que devem ser utilizados para execucao e desenvolvimento.

## Creditos


