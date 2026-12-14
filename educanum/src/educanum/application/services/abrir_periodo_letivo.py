from datetime import date

from educanum.domain.entities.periodo_letivo import PeriodoLetivo
from educanum.domain.repositories.periodo_letivo_repository import (
    PeriodoLetivoRepository,
)


class AbrirPeriodoLetivoService:
    def __init__(self, repository: PeriodoLetivoRepository) -> None:
        self.repository = repository

    def abrir(
        self,
        ano: int,
        semestre: int,
        data_inicio: date,
        data_fim: date,
    ) -> PeriodoLetivo:
        if self.repository.buscar_por_ano_semestre(ano, semestre) is not None:
            raise ValueError(
                f"Já existe um período letivo cadastrado para {ano}.{semestre}."
            )

        periodo = PeriodoLetivo(
            ano=ano,
            semestre=semestre,
            data_inicio=data_inicio,
            data_fim=data_fim,
            aberto=True,
        )

        self.repository.salvar(periodo)

        return periodo
