from datetime import date

import pytest

from educanum.domain.entities.aluno import Aluno


@pytest.fixture
def dados_validos_aluno() -> dict:
    return {
        "id": 1,
        "nome": "Ana Maria Silva",
        "email": "ana.silva@gmail.com",
        "cpf": "12345678909",
        "data_nascimento": date(2000, 5, 15),
        "senha_hash": "hash_seguro_123456",
        "ra": "2026001",
    }


def test_cria_aluno_com_dados_validos(dados_validos_aluno):
    aluno = Aluno(**dados_validos_aluno)

    assert aluno.nome == "Ana Maria Silva"
    assert aluno.email == "ana.silva@gmail.com"
    assert aluno.cpf == "12345678909"
    assert aluno.data_nascimento == date(2000, 5, 15)
    assert aluno.senha_hash == "hash_seguro_123456"
    assert aluno.ra == "2026001"


@pytest.mark.parametrize(
        "email",
        [
            "emailinvalido",
            "email@",
            "@gmail.com",
            "email@gmail",
            "",
            " ",
            "email.com",
            None,
            "a" * 250 + "@gmail.com"
        ]
)
def test_cria_aluno_com_email_invalido(dados_validos_aluno, email):
    dados = dados_validos_aluno.copy()
    dados["email"] = email

    with pytest.raises(ValueError):
        Aluno(**dados)


@pytest.mark.parametrize(
    "email, esperado",
    [
        ("  ANA@GMAIL.COM  ", "ana@gmail.com"),
        ("Usuario@Outlook.com", "usuario@outlook.com"),
    ]
)
def test_normaliza_email(dados_validos_aluno, email, esperado):
    dados = dados_validos_aluno.copy()
    dados["email"] = email

    aluno = Aluno(**dados)

    assert aluno.email == esperado


@pytest.mark.parametrize(
    "cpf",
        [
            "123",
            "123456789",
            "abcdefghijk",
            "",
            "11111111111",
            "00000000000",
            "12345678900",
    ]
)
def test_cria_aluno_com_cpf_invalido(dados_validos_aluno, cpf):
    dados = dados_validos_aluno.copy()
    dados["cpf"] = cpf

    with pytest.raises(ValueError):
        Aluno(**dados)


@pytest.mark.parametrize(
    "cpf, esperado",
    [
        ("529.982.247-25", "52998224725"),
    ]
)
def test_mormaliza_cpf(dados_validos_aluno, cpf, esperado):
    dados = dados_validos_aluno.copy()
    dados["cpf"] = cpf

    aluno = Aluno(**dados)

    assert aluno.cpf == esperado


@pytest.mark.parametrize(
    "data_nascimento, idade_esperada",
    [
        (date(2000, 5, 15), 26),
        (date(2005, 12, 20), 20),
    ]
)
def test_verifica_idade_(dados_validos_aluno, data_nascimento, idade_esperada):
    dados = dados_validos_aluno.copy()
    dados["data_nascimento"] = data_nascimento

    aluno = Aluno(**dados)

    assert aluno.idade == idade_esperada


def test_verifica_dados_do_perfil(dados_validos_aluno):
    aluno = Aluno(**dados_validos_aluno)
    dados = aluno.perfil()

    assert dados["tipo"] == "Aluno"
    assert dados["nome"] == "Ana Maria Silva"
    assert dados["ra"] == "2026001"