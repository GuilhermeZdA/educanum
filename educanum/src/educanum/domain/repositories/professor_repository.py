from abc import ABC, abstractmethod

from src.educanum.domain.entities.professor import Professor


class ProfessorRepository(ABC):
    @abstractmethod
    def salvar(self, professor: Professor) -> None:
        pass

    @abstractmethod
    def buscar_por_cpf(self, cpf: str) -> Professor | None:
        pass

    @abstractmethod
    def buscar_por_email(self, email: str) -> Professor | None:
        pass

    @abstractmethod
    def listar(self) -> list[Professor]:
        pass
