from abc import ABC, abstractmethod

from educanum.domain.entities.organizador import Organizador


class OrganizadorRepository(ABC):
    @abstractmethod
    def salvar(self, organizador: Organizador) -> None:
        pass

    @abstractmethod
    def buscar_por_cpf(self, cpf: str) -> Organizador | None:
        pass

    @abstractmethod
    def buscar_por_email(self, email: str) -> Organizador | None:
        pass

    @abstractmethod
    def listar(self) -> list[Organizador]:
        pass
