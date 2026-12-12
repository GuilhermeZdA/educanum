from abc import ABC, abstractmethod

from educanum.domain.entities.aluno import Aluno


class AlunoRepository(ABC):
    @abstractmethod
    def salvar(self, aluno: Aluno) -> None:
        pass

    @abstractmethod
    def buscar_por_ra(self, ra: str) -> Aluno | None:
        pass

    @abstractmethod
    def buscar_por_cpf(self, cpf: str) -> Aluno | None:
        pass

    @abstractmethod
    def buscar_por_email(self, email: str) -> Aluno | None:
        pass

    @abstractmethod
    def listar(self) -> list[Aluno]:
        pass
