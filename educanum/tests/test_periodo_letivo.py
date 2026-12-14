from datetime import date, datetime

import pytest

from educanum.domain.entities.periodo_letivo import PeriodoLetivo


@pytest.fixture
def dados_validos_periodo() -> dict:
    return {
        "id": 1,
        "ano": 2026,
        "semestre": 2,
        "data_inicio": date(2026, 8, 1),
        "data_fim": date(2026, 12, 15),
    }


def test_cria_periodo_letivo_com_dados_validos(dados_validos_periodo):
    periodo = PeriodoLetivo(**dados_validos_periodo)

    assert periodo.id == 1
    assert periodo.ano == 2026
    assert periodo.semestre == 2
    assert periodo.data_inicio == date(2026, 8, 1)
    assert periodo.data_fim == date(2026, 12, 15)
    assert periodo.aberto is True
    assert periodo.codigo == "2026.2"


def test_fechar_periodo_letivo(dados_validos_periodo):
    periodo = PeriodoLetivo(**dados_validos_periodo)
    periodo.fechar()

    assert periodo.aberto is False


@pytest.mark.parametrize(
    "ano_invalido, excecao",
    [
        ("2026", TypeError),
        (True, TypeError),
        (1999, ValueError),
        (2101, ValueError),
    ],
)
def test_rejeita_ano_invalido(dados_validos_periodo, ano_invalido, excecao):
    dados_validos_periodo["ano"] = ano_invalido

    with pytest.raises(excecao):
        PeriodoLetivo(**dados_validos_periodo)


@pytest.mark.parametrize(
    "semestre_invalido, excecao",
    [
        ("1", TypeError),
        (False, TypeError),
        (0, ValueError),
        (3, ValueError),
    ],
)
def test_rejeita_semestre_invalido(dados_validos_periodo, semestre_invalido, excecao):
    dados_validos_periodo["semestre"] = semestre_invalido

    with pytest.raises(excecao):
        PeriodoLetivo(**dados_validos_periodo)


@pytest.mark.parametrize(
    "data_inicio, data_fim, excecao",
    [
        ("2026-08-01", date(2026, 12, 15), TypeError),
        (datetime(2026, 8, 1, 8, 0), date(2026, 12, 15), TypeError),
        (date(2026, 8, 1), "2026-12-15", TypeError),
        (date(2026, 12, 15), date(2026, 8, 1), ValueError),
        (date(2026, 8, 1), date(2026, 8, 1), ValueError),
    ],
)
def test_rejeita_datas_invalidas(dados_validos_periodo, data_inicio, data_fim, excecao):
    dados_validos_periodo["data_inicio"] = data_inicio
    dados_validos_periodo["data_fim"] = data_fim

    with pytest.raises(excecao):
        PeriodoLetivo(**dados_validos_periodo)
