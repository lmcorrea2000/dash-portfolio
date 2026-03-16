"""
Layout principal do dashboard.
Define a estrutura visual: sidebar de filtros + área de conteúdo.
"""

from dash import dcc, html
import dash_bootstrap_components as dbc


REGIOES = ["Norte", "Nordeste", "Centro-Oeste", "Sudeste", "Sul"]

INDICADORES = [
    {"label": "População", "value": "populacao"},
    {"label": "IDH",       "value": "idh"},
    {"label": "Área (km²)","value": "area_km2"},
]


def build_layout() -> dbc.Container:
    sidebar = dbc.Col(
        [
            html.H4("Filtros", className="mb-3"),
            html.Label("Regiões"),
            dcc.Checklist(
                id="filtro-regioes",
                options=[{"label": f"  {r}", "value": r} for r in REGIOES],
                value=REGIOES,
                inputStyle={"margin-right": "6px"},
                labelStyle={"display": "block", "margin-bottom": "4px"},
            ),
            html.Hr(),
            html.Label("Indicador no mapa"),
            dcc.RadioItems(
                id="filtro-indicador",
                options=INDICADORES,
                value="populacao",
                inputStyle={"margin-right": "6px"},
                labelStyle={"display": "block", "margin-bottom": "4px"},
            ),
        ],
        width=2,
        className="sidebar p-3",
    )

    content = dbc.Col(
        [
            dbc.Row(
                dbc.Col(
                    dcc.Graph(id="mapa-capitais", style={"height": "55vh"}),
                )
            ),
            dbc.Row(
                [
                    dbc.Col(dcc.Graph(id="grafico-barras", style={"height": "35vh"}), width=6),
                    dbc.Col(dcc.Graph(id="grafico-scatter", style={"height": "35vh"}), width=6),
                ],
                className="mt-2",
            ),
        ],
        width=10,
    )

    return dbc.Container(
        [
            dbc.Row(
                dbc.Col(
                    html.H2("Dashboard Geográfico — Capitais Brasileiras", className="py-3 text-center"),
                )
            ),
            dbc.Row([sidebar, content]),
        ],
        fluid=True,
    )
