"""
Componentes de gráficos auxiliares (barras, scatter).
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


def build_bar_populacao(df: pd.DataFrame) -> go.Figure:
    """Gráfico de barras com população por cidade, ordenado."""
    df_sorted = df.sort_values("populacao", ascending=True).tail(15)

    fig = px.bar(
        df_sorted,
        x="populacao",
        y="cidade",
        orientation="h",
        color="regiao",
        color_discrete_sequence=px.colors.qualitative.Bold,
        title="Top 15 Capitais por População",
        labels={"populacao": "População", "cidade": ""},
    )

    fig.update_layout(
        paper_bgcolor="#1e1e2e",
        plot_bgcolor="#1e1e2e",
        font_color="#cdd6f4",
        showlegend=False,
        margin={"t": 40, "b": 20},
    )
    fig.update_xaxes(gridcolor="#313244")
    fig.update_yaxes(gridcolor="#313244")

    return fig


def build_scatter_pop_regiao(df: pd.DataFrame) -> go.Figure:
    """Scatter plot População por cidade, agrupado por região."""
    fig = px.scatter(
        df.sort_values("populacao", ascending=False),
        x="populacao_milhoes",
        y="cidade",
        color="regiao",
        hover_name="cidade",
        color_discrete_sequence=px.colors.qualitative.Bold,
        title="População por Capital (milhões)",
        labels={
            "populacao_milhoes": "População (milhões)",
            "cidade": "",
            "regiao": "Região",
        },
    )

    fig.update_layout(
        paper_bgcolor="#1e1e2e",
        plot_bgcolor="#1e1e2e",
        font_color="#cdd6f4",
        margin={"t": 40, "b": 20},
    )
    fig.update_xaxes(gridcolor="#313244")
    fig.update_yaxes(gridcolor="#313244")

    return fig
