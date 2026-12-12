import re
from datetime import date, datetime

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

        if isinstance(data_nascimento, datetime) or not isinstance(
            data_nascimento, date
        ):
            raise TypeError("data_nascimento deve ser uma instância de datetime.date.")

        hoje = date.today()
        if data_nascimento >= hoje:
            raise ValueError("A data de nascimento não pode estar no futuro.")

        hoje = date.today()
        idade = (
            hoje.year
            - data_nascimento.year
            - ((hoje.month, hoje.day) < (data_nascimento.month, data_nascimento.day))
        )

        if idade < 0 or idade > 120:
            raise ValueError("Data de nascimento fora de uma faixa de idade válida.")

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

        if self.repository.buscar_por_cpf(aluno.cpf):
            raise ValueError("CPF já cadastrado")

        if self.repository.buscar_por_email(aluno.email):
            raise ValueError("Email já cadastrado")

        self.repository.salvar(aluno)

        return aluno
