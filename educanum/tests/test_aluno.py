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
