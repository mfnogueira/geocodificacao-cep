"""
Geração de visualizações e mapas.

Contém funções para criar mapas interativos (Plotly)
e estáticos (Matplotlib) a partir dos dados geocodificados.
"""

import pandas as pd
import plotly.express as px

from .config import (
    MAP_ZOOM,
    MAP_HEIGHT,
    MARKER_SIZE,
    MARKER_COLOR,
    MARKER_OPACITY,
    MAP_STYLE
)


def criar_mapa_interativo(
    df: pd.DataFrame,
    titulo: str = "CEPs geocodificados",
    zoom: int = MAP_ZOOM,
    altura: int = MAP_HEIGHT
):
    """
    Cria um mapa interativo usando Plotly.

    Args:
        df: DataFrame com colunas latitude, longitude, bairro, cep, cidade, estado.
        titulo: Título do mapa.
        zoom: Nível de zoom inicial.
        altura: Altura do mapa em pixels.

    Returns:
        Figura Plotly com o mapa.
    """
    fig = px.scatter_mapbox(
        df,
        lat="latitude",
        lon="longitude",
        hover_name="bairro",
        hover_data={
            "cep": True,
            "cidade": True,
            "estado": True,
            "latitude": False,
            "longitude": False
        },
        zoom=zoom,
        height=altura
    )

    fig.update_layout(
        mapbox_style=MAP_STYLE,
        title=titulo,
        margin={"r": 0, "t": 40, "l": 0, "b": 0}
    )

    fig.update_traces(
        marker=dict(
            size=MARKER_SIZE,
            color=MARKER_COLOR,
            opacity=MARKER_OPACITY
        )
    )

    return fig


def salvar_mapa_html(fig, caminho: str, usar_cdn: bool = True):
    """
    Salva o mapa interativo como arquivo HTML.

    Args:
        fig: Figura Plotly.
        caminho: Caminho do arquivo de saída.
        usar_cdn: Se True, usa CDN para Plotly.js (arquivo menor).
    """
    fig.write_html(
        caminho,
        include_plotlyjs="cdn" if usar_cdn else True
    )
    print(f"Mapa salvo em: {caminho}")


def criar_mapa_estatico(df: pd.DataFrame, titulo: str = "CEPs geocodificados"):
    """
    Cria um mapa estático usando Matplotlib e GeoPandas.

    Args:
        df: DataFrame com colunas latitude e longitude.
        titulo: Título do mapa.

    Returns:
        Tupla (figura, eixo) do Matplotlib.

    Raises:
        ImportError: Se geopandas ou contextily não estiverem instalados.
    """
    try:
        import geopandas as gpd
        import contextily as ctx
        import matplotlib.pyplot as plt
    except ImportError as e:
        raise ImportError(
            "Para usar mapas estáticos, instale: "
            "pip install geopandas contextily matplotlib"
        ) from e

    # Criar GeoDataFrame
    gdf = gpd.GeoDataFrame(
        df,
        geometry=gpd.points_from_xy(df.longitude, df.latitude),
        crs="EPSG:4326"
    )

    # Converter para projeção web
    gdf = gdf.to_crs(epsg=3857)

    # Criar plot
    fig, ax = plt.subplots(figsize=(8, 8))
    gdf.plot(
        ax=ax,
        markersize=60,
        color=MARKER_COLOR,
        edgecolor="white",
        linewidth=0.8,
        alpha=MARKER_OPACITY
    )

    # Adicionar mapa base
    ctx.add_basemap(ax, source=ctx.providers.CartoDB.Positron)

    ax.set_title(titulo, fontsize=14, pad=12)
    ax.axis("off")

    return fig, ax
