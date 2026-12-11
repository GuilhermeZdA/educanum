from educanum.domain.entities.aluno import Aluno
from educanum.domain.repositories.aluno_repository import AlunoRepository


class MemoryAlunoRepository(AlunoRepository):
    def __init__(self):
        self._alunos: dict[str, Aluno] = {}

    def salvar(self, aluno: Aluno) -> None:
        self._alunos[aluno.ra] = aluno

    def buscar_por_ra(self, ra: str) -> Aluno | None:
        return self._alunos.get(ra) 
        
    def listar(self):
        return list(self._alunos.values())