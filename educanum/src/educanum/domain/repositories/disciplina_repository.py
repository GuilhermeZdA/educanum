from abc import ABC, abstractmethod

from educanum.domain.entities.disciplina import Disciplina


class DisciplinaRepository(ABC):
    @abstractmethod
    def salvar(self, disciplina: Disciplina) -> None:
        pass

    @abstractmethod
    def buscar_por_codigo(self, codigo: str) -> Disciplina | None:
        pass

    @abstractmethod
    def listar(self) -> list[Disciplina]:
        pass

    @abstractmethod
    def listar_por_curso(self, curso_codigo: str) -> list[Disciplina]:
        pass
