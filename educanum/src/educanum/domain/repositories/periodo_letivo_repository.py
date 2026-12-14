from abc import ABC, abstractmethod

from educanum.domain.entities.periodo_letivo import PeriodoLetivo


class PeriodoLetivoRepository(ABC):
    @abstractmethod
    def salvar(self, periodo: PeriodoLetivo) -> None:
        pass

    @abstractmethod
    def buscar_por_ano_semestre(self, ano: int, semestre: int) -> PeriodoLetivo | None:
        pass

    @abstractmethod
    def listar(self) -> list[PeriodoLetivo]:
        pass

    @abstractmethod
    def listar_abertos(self) -> list[PeriodoLetivo]:
        pass
