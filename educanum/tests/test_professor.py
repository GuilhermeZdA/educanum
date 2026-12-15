from datetime import date

import pytest

from src.educanum.domain.entities.professor import Professor


@pytest.fixture
def dados_validos_professor() -> dict:
    return {
        "id": 1,
        "nome": "Carlos Eduardo Souza",
        "email": "carlos.souza@ufca.edu.br",
        "cpf": "52998224725",
        "data_nascimento": date(1985, 3, 10),
        "senha_hash": "hash_seguro_123456",
        "titulacao": "Doutor",
        "departamento": "Computação",
        "turmas": ["ES0008", "ES0010"],
        "id_docente": "D2026001",
    }


def test_cria_professor_com_dados_validos(dados_validos_professor):
    professor = Professor(**dados_validos_professor)

    assert professor.nome == "Carlos Eduardo Souza"
    assert professor.email == "carlos.souza@ufca.edu.br"
    assert professor.cpf == "52998224725"
    assert professor.data_nascimento == date(1985, 3, 10)
    assert professor.senha_hash == "hash_seguro_123456"
    assert professor.titulacao == "Doutor"
    assert professor.departamento == "Computação"
    assert professor.turmas == ["ES0008", "ES0010"]
    assert professor.id_docente == "D2026001"


@pytest.mark.parametrize(
    "email",
    [
        "emailinvalido",
        "email@",
        "@ufca.edu.br",
        "email@ufca",
        "",
        " ",
        "email.com",
        None,
        "a" * 250 + "@ufca.edu.br",
    ],
)
def test_cria_professor_com_email_invalido(dados_validos_professor, email):
    dados = dados_validos_professor.copy()
    dados["email"] = email

    with pytest.raises(ValueError):
        Professor(**dados)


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
    ],
)
def test_cria_professor_com_cpf_invalido(dados_validos_professor, cpf):
    dados = dados_validos_professor.copy()
    dados["cpf"] = cpf

    with pytest.raises(ValueError):
        Professor(**dados)
