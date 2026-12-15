from src.educanum.domain.entities.professor import Professor
from src.educanum.domain.repositories.professor_repository import ProfessorRepository


class MemoryProfessorRepositorie(ProfessorRepository):
    def __init__(self):
        self._professores: dict[str, Professor] = {}

    def salvar(self, professor: Professor) -> None:
        for id in self._professores.keys():
            if professor.id == id:
                raise ValueError("Professor já cadastrado!")
        self._professores[professor.id] = professor

    def buscar_por_email(self, email) -> bool:
        for professor in self._professores.values():
            if professor.email == email:
                return professor
        return None

    def buscar_por_cpf(self, cpf) -> bool:
        for professor in self._professores.values():
            if professor.cpf == cpf:
                return professor
        return None
    
    def listar(self) -> list[Professor]:
        return list(self._professores.values())