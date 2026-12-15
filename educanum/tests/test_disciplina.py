import pytest

from educanum.domain.entities.disciplina import Disciplina
from educanum.domain.strategies.estrategia_media import (
    MediaAritmetica,
    MediaComRecuperacao,
    MediaPonderada,
)


@pytest.fixture
def disciplina_base() -> Disciplina:
    return Disciplina(
        codigo="es0001",
        nome="Programação 1",
        carga_horaria=60,
        creditos=4,
        curso_codigo="es",
    )


def test_cria_disciplina_com_dados_validos(disciplina_base):
    assert disciplina_base.codigo == "ES0001"
    assert disciplina_base.nome == "Programação 1"
    assert disciplina_base.carga_horaria == 60
    assert disciplina_base.creditos == 4
    assert disciplina_base.curso_codigo == "ES"
    assert isinstance(disciplina_base.estrategia_media, MediaAritmetica)
    assert disciplina_base.obrigatoria is True
    assert disciplina_base.pre_requisitos == []


def test_gerencia_e_verifica_pre_requisitos(disciplina_base):
    poo = Disciplina(
        codigo="ES0008",
        nome="Programação Orientada a Objetos",
        carga_horaria=60,
        creditos=4,
        curso_codigo="ES",
        pre_requisitos=[disciplina_base],
    )

    assert len(poo.pre_requisitos) == 1
    assert poo.cumpre_pre_requisitos(["ES0001"]) is True
    assert poo.cumpre_pre_requisitos(["ES0002"]) is False


def test_rejeita_auto_pre_requisito_e_duplicidade(disciplina_base):
    with pytest.raises(ValueError):
        disciplina_base.adicionar_pre_requisito(disciplina_base)

    poo = Disciplina(
        codigo="ES0008",
        nome="POO",
        carga_horaria=60,
        creditos=4,
        curso_codigo="ES",
        pre_requisitos=[disciplina_base],
    )
    with pytest.raises(ValueError):
        poo.adicionar_pre_requisito(disciplina_base)


def test_calcula_media_polimorficamente():
    d_ponderada = Disciplina(
        codigo="ES0008",
        nome="POO",
        carga_horaria=60,
        creditos=4,
        curso_codigo="ES",
        estrategia_media=MediaPonderada([1.0, 3.0]),
    )
    assert d_ponderada.calcular_media([6.0, 8.0]) == pytest.approx(7.5)

    d_rec = Disciplina(
        codigo="ES0009",
        nome="Estrutura de Dados",
        carga_horaria=60,
        creditos=4,
        curso_codigo="ES",
        estrategia_media=MediaComRecuperacao(7.0),
    )
    assert d_rec.calcular_media([5.0, 5.0], nota_recuperacao=9.0) == pytest.approx(7.0)


@pytest.mark.parametrize(
    "campo, valor, excecao",
    [
        ("codigo", "", ValueError),
        ("codigo", 123, TypeError),
        ("nome", "  ", ValueError),
        ("nome", "POO  Avançada", ValueError),
        ("carga_horaria", 0, ValueError),
        ("carga_horaria", True, TypeError),
        ("creditos", -2, ValueError),
        ("curso_codigo", "", ValueError),
        ("estrategia_media", "aritmetica", TypeError),
        ("obrigatoria", "sim", TypeError),
    ],
)
def test_rejeita_atributos_invalidos(campo, valor, excecao):
    dados = {
        "codigo": "ES0008",
        "nome": "POO",
        "carga_horaria": 60,
        "creditos": 4,
        "curso_codigo": "ES",
    }
    dados[campo] = valor

    with pytest.raises(excecao):
        Disciplina(**dados)
