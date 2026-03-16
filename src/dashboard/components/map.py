"""
Componente de mapa interativo usando Plotly scatter_mapbox.
Não requer token do Mapbox — usa OpenStreetMap.
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


INDICADORES = {
    "populacao": "População",
    "idh": "IDH",
    "area_km2": "Área (km²)",
}


def build_map(df: pd.DataFrame, indicador: str = "populacao") -> go.Figure:
    """
    Gera o mapa de bolhas com as capitais brasileiras.

    Args:
        df: DataFrame com colunas lat, lon, cidade, estado, regiao e o indicador.
        indicador: Coluna usada para definir o tamanho/cor das bolhas.

    Returns:
        Figura Plotly.
    """
    label = INDICADORES.get(indicador, indicador)

    fig = px.scatter_mapbox(
        df,
        lat="lat",
        lon="lon",
        size=indicador,
        color="regiao",
        hover_name="cidade",
        hover_data={
            "estado": True,
            "populacao": ":,.0f",
            "idh": True,
            "area_km2": ":,.0f",
            "lat": False,
            "lon": False,
        },
        color_discrete_sequence=px.colors.qualitative.Bold,
        size_max=50,
        zoom=3.2,
        center={"lat": -14.0, "lon": -51.0},
        mapbox_style="open-street-map",
        title=f"Capitais Brasileiras — {label}",
    )

    fig.update_layout(
        margin={"r": 0, "t": 40, "l": 0, "b": 0},
        legend_title_text="Região",
        paper_bgcolor="#1e1e2e",
        font_color="#cdd6f4",
    )

    return fig
