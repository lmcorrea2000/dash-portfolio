# Dashboard Geográfico — Capitais Brasileiras

Dashboard interativo com mapa e gráficos sobre as capitais brasileiras, construído com Python puro usando Dash e Plotly.

## Funcionalidades

- Mapa de bolhas interativo com todas as 27 capitais
- Filtro por região (Norte, Nordeste, Centro-Oeste, Sudeste, Sul)
- Seletor de indicador no mapa: População, IDH ou Área
- Gráfico de barras com top 15 capitais por população
- Scatter plot IDH x População

## Stack

| Biblioteca | Função |
|---|---|
| [Dash](https://dash.plotly.com/) | Framework de frontend em Python |
| [Plotly](https://plotly.com/python/) | Gráficos interativos |
| [Pandas](https://pandas.pydata.org/) | Manipulação de dados |
| [Dash Bootstrap Components](https://dash-bootstrap-components.opensource.faculty.ai/) | Tema e layout responsivo |

## Instalação

**Pré-requisitos:** Python 3.10+

```bash
# 1. Clonar o repositório
git clone https://github.com/seu-usuario/dash-portfolio.git
cd dash-portfolio

# 2. Criar e ativar o ambiente virtual
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # Linux/Mac

# 3. Instalar o projeto
pip install -e .
```

## Como rodar

```bash
python -m dashboard.app
```

Acesse em: http://localhost:8050

## Testes

```bash
pip install pytest
pytest tests/
```

## Estrutura do projeto

```
dash-portfolio/
├── src/
│   └── dashboard/
│       ├── app.py               # Entry point
│       ├── data/
│       │   └── loader.py        # Carregamento e filtragem dos dados
│       ├── components/
│       │   ├── map.py           # Mapa interativo
│       │   └── charts.py        # Gráficos auxiliares
│       ├── layout/
│       │   └── main.py          # Estrutura visual da página
│       └── callbacks/
│           └── interactions.py  # Lógica de interatividade
├── tests/
│   └── test_loader.py
├── assets/
│   └── style.css
├── pyproject.toml
└── requirements.txt
```
