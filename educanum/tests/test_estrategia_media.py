import pytest

from educanum.domain.strategies.estrategia_media import (
    MediaAritmetica,
    MediaComRecuperacao,
    MediaPonderada,
)


def test_media_aritmetica():
    estrategia = MediaAritmetica()
    assert estrategia.calcular([7.0, 8.0, 9.0]) == pytest.approx(8.0)


def test_media_ponderada_com_pesos():
    estrategia = MediaPonderada(pesos=[2.0, 3.0])
    assert estrategia.pesos == [2.0, 3.0]
    assert estrategia.calcular([6.0, 8.5]) == pytest.approx(7.5)


def test_media_ponderada_sem_pesos_usa_pesos_iguais():
    estrategia = MediaPonderada()
    assert estrategia.calcular([6.0, 8.0]) == pytest.approx(7.0)


def test_media_ponderada_rejeita_quantidade_diferente_de_pesos():
    estrategia = MediaPonderada(pesos=[1.0, 2.0])
    with pytest.raises(ValueError):
        estrategia.calcular([7.0, 8.0, 9.0])


@pytest.mark.parametrize(
    "pesos, excecao",
    [
        ([], ValueError),
        ([0, 2], ValueError),
        ([-1, 2], ValueError),
        (["2", 3], TypeError),
        ([True, 2], TypeError),
    ],
)
def test_media_ponderada_rejeita_pesos_invalidos(pesos, excecao):
    with pytest.raises(excecao):
        MediaPonderada(pesos=pesos)


def test_media_com_recuperacao_aprovado_direto():
    estrategia = MediaComRecuperacao(media_minima=7.0)
    assert estrategia.media_minima == 7.0
    assert estrategia.calcular([7.0, 8.0], nota_recuperacao=2.0) == pytest.approx(7.5)


def test_media_com_recuperacao_recalcula_quando_abaixo_da_minima():
    estrategia = MediaComRecuperacao(media_minima=7.0)
    assert estrategia.calcular([5.0, 6.0]) == pytest.approx(5.5)
    assert estrategia.calcular([5.0, 6.0], nota_recuperacao=8.5) == pytest.approx(7.0)


@pytest.mark.parametrize(
    "notas, excecao",
    [
        ([], ValueError),
        ([11.0], ValueError),
        ([-1.0], ValueError),
        (["8.0"], TypeError),
        ([True], TypeError),
    ],
)
def test_rejeita_notas_invalidas(notas, excecao):
    estrategia = MediaAritmetica()
    with pytest.raises(excecao):
        estrategia.calcular(notas)
