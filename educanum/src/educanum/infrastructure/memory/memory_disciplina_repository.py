from educanum.domain.entities.disciplina import Disciplina
from educanum.domain.repositories.disciplina_repository import DisciplinaRepository


class MemoryDisciplinaRepository(DisciplinaRepository):
    def __init__(self) -> None:
        self._disciplinas: dict[str, Disciplina] = {}

    def salvar(self, disciplina: Disciplina) -> None:
        if disciplina.codigo in self._disciplinas:
            raise ValueError("Disciplina já cadastrada!")
        self._disciplinas[disciplina.codigo] = disciplina

    def buscar_por_codigo(self, codigo: str) -> Disciplina | None:
        return self._disciplinas.get(codigo.strip().upper())

    def listar(self) -> list[Disciplina]:
        return list(self._disciplinas.values())

    def listar_por_curso(self, curso_codigo: str) -> list[Disciplina]:
        curso_normalizado = curso_codigo.strip().upper()
        return [
            disciplina
            for disciplina in self._disciplinas.values()
            if disciplina.curso_codigo == curso_normalizado
        ]
