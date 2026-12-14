from educanum.domain.entities.organizador import Organizador
from educanum.domain.repositories.organizador_repository import OrganizadorRepository


class MemoryOrganizadorRepository(OrganizadorRepository):
    def __init__(self):
        self._organizadores = {}

    def salvar(self, organizador: Organizador) -> None:
        if organizador.cpf in self._organizadores:
            raise ValueError("Organizador já cadastrado!")
        self._organizadores[organizador.cpf] = organizador

    def buscar_por_cpf(self, cpf: str) -> Organizador | None:
        return self._organizadores.get(cpf)

    def buscar_por_email(self, email: str) -> Organizador | None:
        for organizador in self._organizadores.values():
            if organizador.email == email:
                return organizador
        return None

    def listar(self) -> list[Organizador]:
        return list(self._organizadores.values())
