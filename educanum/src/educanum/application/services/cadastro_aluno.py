import re
from datetime import date

from educanum.application.services.hash import HashServices
from educanum.domain.entities.aluno import Aluno
from educanum.domain.repositories.aluno_repository import AlunoRepository


class CadastroAlunoService:
    def __init__(self, repository: AlunoRepository):
        self.repository = repository

    def cadastrar(
        self,
        nome: str,
        email: str,
        cpf: str,
        data_nascimento: date,
        senha: str,
    ) -> Aluno:
        if not isinstance(senha, str) or not senha.strip():
            raise ValueError("Senha deve ser uma string não vazia!")

        if len(senha) < 8:
            raise ValueError("A senha deve conter pelomenos 8 caracteres!")

        if not re.search(r"[A-Z]", senha):
            raise ValueError("A senha deve conter pelo menos uma letra maiúscula.")

        if not re.search(r"[a-z]", senha):
            raise ValueError("A senha deve conter pelo menos uma letra minúscula.")

        if not re.search(r"[0-9]", senha):
            raise ValueError("A senha deve conter pelo menos uma números.")

        if not re.search(r"[!@#$%¨&*]", senha):
            raise ValueError("A senha deve conter pelo menos um caractere especial.")

        senha_hash = senha.strip()
        senha_hash = HashServices.criptografar(senha)

        aluno = Aluno(nome, email, cpf, data_nascimento, senha_hash)

        if self.repository.buscar_por_ra(aluno.ra):
            raise ValueError("RA já cadastrado")

        self.repository.salvar(aluno)

        return aluno
