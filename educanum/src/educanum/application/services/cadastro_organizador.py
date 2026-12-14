import re
from datetime import date

from educanum.application.services.hash import HashServices
from educanum.domain.entities.organizador import Organizador


class CadastroOrganizadorService:
    def __init__(self, repository):
        self.repository = repository

    def cadastrar(self, nome, email, cpf, data_nascimento, senha) -> Organizador:
        if data_nascimento >= date.today():
            raise ValueError("Data de nascimento inválida.")

        if len(senha) < 8:
            raise ValueError("A senha deve ter pelo menos 8 caracteres.")
        if not re.search(r"[A-Z]", senha):
            raise ValueError("A senha precisa de uma letra maiúscula.")
        if not re.search(r"[a-z]", senha):
            raise ValueError("A senha precisa de uma letra minúscula.")
        if not re.search(r"[0-9]", senha):
            raise ValueError("A senha precisa de um número.")
        if not re.search(r"[!@#$%^&*]", senha):
            raise ValueError("A senha precisa de um caractere especial.")

        senha_hash = HashServices.criptografar(senha)
        organizador = Organizador(
            nome=nome,
            email=email,
            cpf=cpf,
            senha_hash=senha_hash,
            data_nascimento=data_nascimento,
        )

        if self.repository.buscar_por_cpf(organizador.cpf):
            raise ValueError("CPF já cadastrado")
        if self.repository.buscar_por_email(organizador.email):
            raise ValueError("Email já cadastrado")

        self.repository.salvar(organizador)
        return organizador
