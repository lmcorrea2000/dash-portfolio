"""
Callbacks do Dash — conectam os filtros da sidebar aos gráficos.

Em Dash, callbacks são funções Python que reagem a mudanças na UI
e retornam novos valores para os componentes de saída.
"""

from dash import Input, Output, callback

from dashboard.data.loader import get_capitais, filtrar_por_regiao
from dashboard.components.map import build_map
from dashboard.components.charts import build_bar_populacao, build_scatter_pop_regiao


def register_callbacks(app):
    """Registra todos os callbacks no app Dash."""

    @app.callback(
        Output("mapa-capitais", "figure"),
        Output("grafico-barras", "figure"),
        Output("grafico-scatter", "figure"),
        Input("filtro-regioes", "value"),
        Input("filtro-indicador", "value"),
    )
    def atualizar_graficos(regioes_selecionadas, indicador):
        df = get_capitais()
        df = filtrar_por_regiao(df, regioes_selecionadas)

        return (
            build_map(df, indicador),
            build_bar_populacao(df),
            build_scatter_pop_regiao(df),
        )
