from datetime import date

from .pessoa import Pessoa


class Professor(Pessoa):
    def __init__(
        self,
        nome: str,
        email: str,
        cpf: str,
        senha_hash: str,
        data_nascimento: date,
        titulacao: str,
        departamento: str,
        turmas: list,
        id_docente: str,
        id: int | None = None,
        
    ):
        super().__init__(
            id = id,
            nome = nome,
            email = email,
            cpf = cpf,
            senha_hash = senha_hash,
            data_nascimento = data_nascimento
        )
        self.titulacao = titulacao
        self.departamento = departamento
        self.turmas = turmas
        self.id_docente = id_docente

    def perfil(self) -> str:
        return {
            "tipo": "Professor",
            "nome": self.nome,
            "titulação": self.titulacao,
            "turmas": self.turmas # Pode mudar
        }