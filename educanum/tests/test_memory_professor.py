from datetime import date

import pytest

from src.educanum.domain.entities.professor import Professor
from src.educanum.infrastructure.memory.memory_professor_repository import (
    MemoryProfessorRepositorie,
)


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
        "turmas": ["ES0008"],
        "id_docente": "D2026001",
    }


@pytest.fixture
def repositorio() -> MemoryProfessorRepositorie:
    return MemoryProfessorRepositorie()


def test_salva_e_busca_professor_por_cpf_e_email(repositorio, dados_validos_professor):
    professor = Professor(**dados_validos_professor)
    outro = Professor(
        **{
            **dados_validos_professor,
            "id": 2,
            "cpf": "11144477735",
            "email": "maria.lima@ufca.edu.br",
            "id_docente": "D2026002",
        }
    )

    repositorio.salvar(professor)
    repositorio.salvar(outro)

    assert repositorio.listar() == [professor, outro]
    assert repositorio.buscar_por_cpf("52998224725") is professor
    assert repositorio.buscar_por_email("maria.lima@ufca.edu.br") is outro
    assert repositorio.buscar_por_cpf("00000000191") is None
    assert repositorio.buscar_por_email("naoexiste@ufca.edu.br") is None


def test_rejeita_professor_duplicado(repositorio, dados_validos_professor):
    repositorio.salvar(Professor(**dados_validos_professor))

    with pytest.raises(ValueError):
        repositorio.salvar(Professor(**dados_validos_professor))

    assert len(repositorio.listar()) == 1
