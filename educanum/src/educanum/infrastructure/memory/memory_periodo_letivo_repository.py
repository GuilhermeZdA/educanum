from educanum.domain.entities.periodo_letivo import PeriodoLetivo
from educanum.domain.repositories.periodo_letivo_repository import (
    PeriodoLetivoRepository,
)


class MemoryPeriodoLetivoRepository(PeriodoLetivoRepository):
    def __init__(self) -> None:
        self._periodos: dict[tuple[int, int], PeriodoLetivo] = {}

    def salvar(self, periodo: PeriodoLetivo) -> None:
        chave = (periodo.ano, periodo.semestre)
        if chave in self._periodos:
            raise ValueError("Período letivo já cadastrado!")
        self._periodos[chave] = periodo

    def buscar_por_ano_semestre(self, ano: int, semestre: int) -> PeriodoLetivo | None:
        return self._periodos.get((ano, semestre))

    def listar(self) -> list[PeriodoLetivo]:
        return list(self._periodos.values())

    def listar_abertos(self) -> list[PeriodoLetivo]:
        return [periodo for periodo in self._periodos.values() if periodo.aberto]
