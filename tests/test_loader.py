"""Testes do módulo de dados."""

import pandas as pd
import pytest

from dashboard.data.loader import get_capitais, filtrar_por_regiao


def test_get_capitais_retorna_dataframe():
    df = get_capitais()
    assert isinstance(df, pd.DataFrame)
    assert len(df) == 27


def test_get_capitais_colunas_obrigatorias():
    df = get_capitais()
    colunas = {"cidade", "estado", "regiao", "lat", "lon", "populacao", "idh"}
    assert colunas.issubset(df.columns)


def test_filtrar_por_regiao_sul():
    df = get_capitais()
    df_sul = filtrar_por_regiao(df, ["Sul"])
    assert len(df_sul) == 3
    assert set(df_sul["regiao"]) == {"Sul"}


def test_filtrar_por_regiao_vazia_retorna_todos():
    df = get_capitais()
    df_filtrado = filtrar_por_regiao(df, [])
    assert len(df_filtrado) == len(df)
