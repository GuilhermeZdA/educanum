import pytest

from educanum.application.services.cadastrar_disciplina import (
    CadastrarDisciplinaService,
)
from educanum.domain.strategies.estrategia_media import (
    MediaComRecuperacao,
    MediaPonderada,
)
from educanum.infrastructure.memory.memory_disciplina_repository import (
    MemoryDisciplinaRepository,
)


@pytest.fixture
def repository() -> MemoryDisciplinaRepository:
    return MemoryDisciplinaRepository()


@pytest.fixture
def service(repository) -> CadastrarDisciplinaService:
    return CadastrarDisciplinaService(repository)


def test_cadastra_disciplina_vinculada_ao_curso(service, repository):
    disciplina = service.cadastrar(
        codigo="es0001",
        nome="Programação 1",
        carga_horaria=60,
        creditos=4,
        curso_codigo="es",
        estrategia_media=MediaPonderada([2.0, 3.0]),
    )

    assert disciplina.codigo == "ES0001"
    assert disciplina.curso_codigo == "ES"
    assert isinstance(disciplina.estrategia_media, MediaPonderada)
    assert repository.buscar_por_codigo("ES0001") == disciplina
    assert repository.listar_por_curso("ES") == [disciplina]


def test_cadastra_disciplina_com_pre_requisitos(service):
    prog1 = service.cadastrar(
        codigo="ES0001",
        nome="Programação 1",
        carga_horaria=60,
        creditos=4,
        curso_codigo="ES",
    )

    poo = service.cadastrar(
        codigo="ES0008",
        nome="Programação Orientada a Objetos",
        carga_horaria=60,
        creditos=4,
        curso_codigo="ES",
        estrategia_media=MediaComRecuperacao(),
        codigos_pre_requisitos=["es0001"],
    )

    assert poo.pre_requisitos == [prog1]
    assert poo.cumpre_pre_requisitos(["ES0001"]) is True
    assert poo.cumpre_pre_requisitos([]) is False


def test_rejeita_pre_requisito_inexistente(service):
    with pytest.raises(ValueError, match="ES9999"):
        service.cadastrar(
            codigo="ES0008",
            nome="POO",
            carga_horaria=60,
            creditos=4,
            curso_codigo="ES",
            codigos_pre_requisitos=["ES9999"],
        )


def test_rejeita_codigo_duplicado(service):
    service.cadastrar(
        codigo="ES0001",
        nome="Programação 1",
        carga_horaria=60,
        creditos=4,
        curso_codigo="ES",
    )

    with pytest.raises(ValueError, match="ES0001"):
        service.cadastrar(
            codigo="es0001",
            nome="Outra Disciplina",
            carga_horaria=60,
            creditos=4,
            curso_codigo="ES",
        )
