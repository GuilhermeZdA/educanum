from educanum.domain.entities.aluno import Aluno
from educanum.domain.repositories.aluno_repository import AlunoRepository


class MemoryAlunoRepository(AlunoRepository):
    def __init__(self):
        self._alunos: dict[str, Aluno] = {}

    def salvar(self, aluno: Aluno) -> None:
        for ra in self._alunos.keys():
            if aluno.ra == ra:
                raise ValueError("Aluno já cadastrado!")
        self._alunos[aluno.ra] = aluno

    def buscar_por_ra(self, ra: str) -> Aluno | None:
        return self._alunos.get(ra)

    def listar(self):
        return list(self._alunos.values())

    def buscar_por_email(self, email) -> bool:
        for aluno in self._alunos.values():
            if aluno.email == email:
                return aluno
        return None

    def buscar_por_cpf(self, cpf) -> bool:
        for aluno in self._alunos.values():
            if aluno.cpf == cpf:
                return aluno
        return None
