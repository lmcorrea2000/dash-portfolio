"""
Módulo responsável por carregar e preparar os dados das cidades brasileiras.
Os dados incluem capitais estaduais com coordenadas geográficas e indicadores.
"""

import pandas as pd


def get_capitais() -> pd.DataFrame:
    """Retorna DataFrame com dados das capitais brasileiras."""
    dados = [
        # Norte
        {"cidade": "Manaus",         "estado": "AM", "regiao": "Norte",    "lat": -3.1019, "lon": -60.0250, "populacao": 2255903, "idh": 0.737, "area_km2": 11401},
        {"cidade": "Belém",          "estado": "PA", "regiao": "Norte",    "lat": -1.4558, "lon": -48.5044, "populacao": 1499641, "idh": 0.746, "area_km2": 1059},
        {"cidade": "Porto Velho",    "estado": "RO", "regiao": "Norte",    "lat": -8.7612, "lon": -63.9004, "populacao": 548952,  "idh": 0.736, "area_km2": 34090},
        {"cidade": "Rio Branco",     "estado": "AC", "regiao": "Norte",    "lat": -9.9754, "lon": -67.8249, "populacao": 413418,  "idh": 0.727, "area_km2": 8835},
        {"cidade": "Macapá",         "estado": "AP", "regiao": "Norte",    "lat": 0.0349,  "lon": -51.0694, "populacao": 523388,  "idh": 0.733, "area_km2": 6563},
        {"cidade": "Boa Vista",      "estado": "RR", "regiao": "Norte",    "lat": 2.8235,  "lon": -60.6758, "populacao": 419652,  "idh": 0.752, "area_km2": 5687},
        {"cidade": "Palmas",         "estado": "TO", "regiao": "Norte",    "lat": -10.1837,"lon": -48.3336, "populacao": 311764,  "idh": 0.788, "area_km2": 2219},
        # Nordeste
        {"cidade": "Fortaleza",      "estado": "CE", "regiao": "Nordeste", "lat": -3.7172, "lon": -38.5431, "populacao": 2703391, "idh": 0.754, "area_km2": 314},
        {"cidade": "Salvador",       "estado": "BA", "regiao": "Nordeste", "lat": -12.9777,"lon": -38.5016, "populacao": 2900319, "idh": 0.759, "area_km2": 693},
        {"cidade": "Recife",         "estado": "PE", "regiao": "Nordeste", "lat": -8.0476, "lon": -34.8770, "populacao": 1653461, "idh": 0.772, "area_km2": 218},
        {"cidade": "São Luís",       "estado": "MA", "regiao": "Nordeste", "lat": -2.5297, "lon": -44.3028, "populacao": 1108975, "idh": 0.768, "area_km2": 591},
        {"cidade": "Maceió",         "estado": "AL", "regiao": "Nordeste", "lat": -9.6658, "lon": -35.7350, "populacao": 1025360, "idh": 0.721, "area_km2": 509},
        {"cidade": "Natal",          "estado": "RN", "regiao": "Nordeste", "lat": -5.7945, "lon": -35.2110, "populacao": 890480,  "idh": 0.763, "area_km2": 167},
        {"cidade": "Teresina",       "estado": "PI", "regiao": "Nordeste", "lat": -5.0892, "lon": -42.8019, "populacao": 868075,  "idh": 0.751, "area_km2": 1392},
        {"cidade": "João Pessoa",    "estado": "PB", "regiao": "Nordeste", "lat": -7.1195, "lon": -34.8450, "populacao": 817511,  "idh": 0.763, "area_km2": 211},
        {"cidade": "Aracaju",        "estado": "SE", "regiao": "Nordeste", "lat": -10.9472,"lon": -37.0731, "populacao": 672612,  "idh": 0.770, "area_km2": 182},
        # Centro-Oeste
        {"cidade": "Brasília",       "estado": "DF", "regiao": "Centro-Oeste", "lat": -15.7801,"lon": -47.9292, "populacao": 3094325, "idh": 0.824, "area_km2": 5760},
        {"cidade": "Goiânia",        "estado": "GO", "regiao": "Centro-Oeste", "lat": -16.6869,"lon": -49.2648, "populacao": 1555626, "idh": 0.799, "area_km2": 739},
        {"cidade": "Cuiabá",         "estado": "MT", "regiao": "Centro-Oeste", "lat": -15.5961,"lon": -56.0969, "populacao": 618124,  "idh": 0.785, "area_km2": 3224},
        {"cidade": "Campo Grande",   "estado": "MS", "regiao": "Centro-Oeste", "lat": -20.4697,"lon": -54.6201, "populacao": 916001,  "idh": 0.784, "area_km2": 8092},
        # Sudeste
        {"cidade": "São Paulo",      "estado": "SP", "regiao": "Sudeste",  "lat": -23.5505,"lon": -46.6333, "populacao": 12396372,"idh": 0.805, "area_km2": 1521},
        {"cidade": "Rio de Janeiro", "estado": "RJ", "regiao": "Sudeste",  "lat": -22.9068,"lon": -43.1729, "populacao": 6775561, "idh": 0.799, "area_km2": 1200},
        {"cidade": "Belo Horizonte", "estado": "MG", "regiao": "Sudeste",  "lat": -19.9167,"lon": -43.9345, "populacao": 2530701, "idh": 0.810, "area_km2": 331},
        {"cidade": "Vitória",        "estado": "ES", "regiao": "Sudeste",  "lat": -20.3155,"lon": -40.3128, "populacao": 365855,  "idh": 0.845, "area_km2": 98},
        # Sul
        {"cidade": "Curitiba",       "estado": "PR", "regiao": "Sul",      "lat": -25.4290,"lon": -49.2671, "populacao": 1948626, "idh": 0.823, "area_km2": 435},
        {"cidade": "Porto Alegre",   "estado": "RS", "regiao": "Sul",      "lat": -30.0346,"lon": -51.2177, "populacao": 1488252, "idh": 0.805, "area_km2": 496},
        {"cidade": "Florianópolis",  "estado": "SC", "regiao": "Sul",      "lat": -27.5954,"lon": -48.5480, "populacao": 516524,  "idh": 0.847, "area_km2": 675},
    ]
    df = pd.DataFrame(dados)
    df["populacao_milhoes"] = (df["populacao"] / 1_000_000).round(2)
    return df


def filtrar_por_regiao(df: pd.DataFrame, regioes: list[str]) -> pd.DataFrame:
    """Filtra o DataFrame por lista de regiões."""
    if not regioes:
        return df
    return df[df["regiao"].isin(regioes)]
