from datetime import date

import pytest

from educanum.application.services.abrir_periodo_letivo import (
    AbrirPeriodoLetivoService,
)
from educanum.infrastructure.memory.memory_periodo_letivo_repository import (
    MemoryPeriodoLetivoRepository,
)


@pytest.fixture
def repository() -> MemoryPeriodoLetivoRepository:
    return MemoryPeriodoLetivoRepository()


@pytest.fixture
def service(repository) -> AbrirPeriodoLetivoService:
    return AbrirPeriodoLetivoService(repository)


def test_abre_periodo_letivo_e_disponibiliza_para_turmas(service, repository):
    periodo = service.abrir(
        ano=2026,
        semestre=2,
        data_inicio=date(2026, 8, 1),
        data_fim=date(2026, 12, 15),
    )

    assert periodo.ano == 2026
    assert periodo.semestre == 2
    assert periodo.aberto is True
    assert periodo in repository.listar_abertos()
    assert len(repository.listar()) == 1


def test_recusa_abertura_de_periodo_duplicado(service):
    service.abrir(
        ano=2026,
        semestre=2,
        data_inicio=date(2026, 8, 1),
        data_fim=date(2026, 12, 15),
    )

    with pytest.raises(ValueError, match="2026.2"):
        service.abrir(
            ano=2026,
            semestre=2,
            data_inicio=date(2026, 8, 10),
            data_fim=date(2026, 12, 20),
        )


def test_permite_abrir_semestres_diferentes_no_mesmo_ano(service, repository):
    p1 = service.abrir(
        ano=2026,
        semestre=1,
        data_inicio=date(2026, 2, 1),
        data_fim=date(2026, 6, 30),
    )
    p2 = service.abrir(
        ano=2026,
        semestre=2,
        data_inicio=date(2026, 8, 1),
        data_fim=date(2026, 12, 15),
    )

    assert len(repository.listar_abertos()) == 2
    assert repository.buscar_por_ano_semestre(2026, 1) == p1
    assert repository.buscar_por_ano_semestre(2026, 2) == p2
