"""
Módulo responsável por carregar e preparar os dados das capitais brasileiras.

Todas as informações são consultadas de APIs externas — nenhum dado fixo no código.

Fluxo:
    1. Wikidata SPARQL  → capitais, coordenadas, estado, região
    2. IBGE Localidades → código IBGE de cada município (para consultar o SIDRA)
    3. IBGE SIDRA       → população estimada mais recente

Cache com lru_cache: a API é consultada uma única vez por sessão.
"""

import functools
import unicodedata

import pandas as pd
import requests

# ---------------------------------------------------------------------------
# URLs das APIs
# ---------------------------------------------------------------------------

WIKIDATA_URL = "https://query.wikidata.org/sparql"
IBGE_MUNICIPIOS_URL = "https://servicodados.ibge.gov.br/api/v1/localidades/municipios"
IBGE_SIDRA_URL = "https://apisidra.ibge.gov.br/values"

# ---------------------------------------------------------------------------
# Query SPARQL — Wikidata
# Retorna as 27 capitais estaduais do Brasil com coordenadas e região.
# ---------------------------------------------------------------------------

WIKIDATA_QUERY = """
SELECT ?capitalLabel ?lat ?lon ?estadoISO ?regiaoLabel WHERE {
  wd:Q155 wdt:P150 ?estado.    # entidades administrativas contidas no Brasil
  ?estado wdt:P36  ?capital.   # tem capital
  ?estado wdt:P300 ?estadoISO. # código ISO 3166-2 (ex: "BR-AM")
  OPTIONAL { ?estado wdt:P131 ?regiao. }

  ?capital p:P625 ?coordStatement.
  ?coordStatement psv:P625 ?coordNode.
  ?coordNode wikibase:geoLatitude  ?lat.
  ?coordNode wikibase:geoLongitude ?lon.

  SERVICE wikibase:label { bd:serviceParam wikibase:language "pt,en". }
}
ORDER BY ?estadoISO
"""

# ---------------------------------------------------------------------------
# Funções auxiliares
# ---------------------------------------------------------------------------


def _normalizar(texto: str) -> str:
    """Remove acentos e converte para minúsculas (para comparação entre APIs)."""
    sem_acento = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return sem_acento.lower().strip()


def _buscar_capitais_wikidata() -> pd.DataFrame:
    """
    Consulta o Wikidata via SPARQL e retorna as capitais estaduais do Brasil.
    Retorna colunas: cidade, estado (sigla), regiao, lat, lon.
    """
    response = requests.get(
        WIKIDATA_URL,
        params={"query": WIKIDATA_QUERY, "format": "json"},
        headers={"User-Agent": "dash-portfolio/1.0 (aprendizado)"},
        timeout=20,
    )
    response.raise_for_status()

    resultados = response.json()["results"]["bindings"]

    if not resultados:
        raise RuntimeError("Wikidata retornou 0 resultados. Verifique a query SPARQL.")

    linhas = []
    for r in resultados:
        sigla = r["estadoISO"]["value"].replace("BR-", "")  # "BR-AM" → "AM"
        linhas.append({
            "cidade": r["capitalLabel"]["value"],
            "estado": sigla,
            "regiao": r.get("regiaoLabel", {}).get("value", "Não informado"),
            "lat": float(r["lat"]["value"]),
            "lon": float(r["lon"]["value"]),
        })

    return pd.DataFrame(linhas)


def _buscar_codigos_ibge(pares_cidade_estado: list[tuple[str, str]]) -> dict[tuple, dict]:
    """
    Consulta o IBGE Localidades para obter código IBGE e região de cada capital.
    Retorna dict: (cidade, estado) → {"codigo": int, "regiao": str}

    Também resolve o NoneType: alguns municípios (ex: Fernando de Noronha)
    não têm microrregião — esses são ignorados no índice.
    """
    response = requests.get(IBGE_MUNICIPIOS_URL, timeout=20)
    response.raise_for_status()

    municipios = response.json()

    # Monta índice: (nome_normalizado, sigla_uf) → {codigo, regiao}
    indice = {}
    for m in municipios:
        if m.get("microrregiao") is None:
            continue
        uf = m["microrregiao"]["mesorregiao"]["UF"]
        chave = (_normalizar(m["nome"]), uf["sigla"])
        indice[chave] = {
            "codigo": m["id"],
            "regiao": uf["regiao"]["nome"],  # "Norte", "Nordeste", etc.
        }

    resultado = {}
    for cidade, estado in pares_cidade_estado:
        chave = (_normalizar(cidade), estado)

        if chave in indice:
            resultado[(cidade, estado)] = indice[chave]
        else:
            # Fallback: Wikidata às vezes retorna "São Luís do Maranhão",
            # mas o IBGE registra apenas "São Luís".
            for sep in (" do ", " de ", " da ", " dos ", " das "):
                nome_curto = _normalizar(cidade.split(sep)[0])
                chave_curta = (nome_curto, estado)
                if chave_curta in indice:
                    resultado[(cidade, estado)] = indice[chave_curta]
                    break

    return resultado


def _buscar_populacao_sidra(codigos: list[int]) -> dict[int, int]:
    """
    Consulta a API SIDRA do IBGE — tabela 6579 (Estimativas Populacionais).
    Variável 9324 = população estimada. p/last = último ano disponível.
    """
    codigos_str = ",".join(str(c) for c in codigos)
    url = f"{IBGE_SIDRA_URL}/t/6579/n6/{codigos_str}/v/9324/p/last/d/v9324%200"

    response = requests.get(url, timeout=20)
    response.raise_for_status()

    dados = response.json()
    # O primeiro item é o cabeçalho — pula com [1:]
    # D1C = código do município, V = valor (população)
    return {int(item["D1C"]): int(item["V"]) for item in dados[1:]}


# ---------------------------------------------------------------------------
# Função principal (com cache)
# ---------------------------------------------------------------------------


@functools.lru_cache(maxsize=1)
def get_capitais() -> pd.DataFrame:
    """
    Retorna DataFrame com dados das 27 capitais brasileiras.
    Consulta 3 APIs externas e combina os resultados.
    Resultado em cache para não repetir chamadas durante a sessão.
    """
    # 1. Capitais + coordenadas + estado + região
    df = _buscar_capitais_wikidata()

    # 2. Códigos IBGE para cada capital
    pares = list(zip(df["cidade"], df["estado"]))
    codigos_map = _buscar_codigos_ibge(pares)

    df["codigo_ibge"] = df.apply(
        lambda r: (codigos_map.get((r["cidade"], r["estado"])) or {}).get("codigo"), axis=1
    )
    df["regiao"] = df.apply(
        lambda r: (codigos_map.get((r["cidade"], r["estado"])) or {}).get("regiao", r["regiao"]), axis=1
    )
    df = df.dropna(subset=["codigo_ibge"])
    df["codigo_ibge"] = df["codigo_ibge"].astype(int)

    # 3. População estimada
    populacao_map = _buscar_populacao_sidra(df["codigo_ibge"].tolist())
    df["populacao"] = df["codigo_ibge"].map(populacao_map)
    df["populacao_milhoes"] = (df["populacao"] / 1_000_000).round(2)

    return df.reset_index(drop=True)


def filtrar_por_regiao(df: pd.DataFrame, regioes: list[str]) -> pd.DataFrame:
    """Filtra o DataFrame por lista de regiões."""
    if not regioes:
        return df
    return df[df["regiao"].isin(regioes)]
