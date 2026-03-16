"""
Entry point do dashboard.
Execute com: python -m dashboard.app  ou  dashboard (se instalado via pip)
"""

import dash
import dash_bootstrap_components as dbc

from dashboard.layout.main import build_layout
from dashboard.callbacks.interactions import register_callbacks


def create_app() -> dash.Dash:
    app = dash.Dash(
        __name__,
        external_stylesheets=[dbc.themes.CYBORG],
        title="Geo Dashboard BR",
    )
    app.layout = build_layout()
    register_callbacks(app)
    return app


def main():
    app = create_app()
    app.run(debug=True)


if __name__ == "__main__":
    main()
