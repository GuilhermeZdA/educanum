from datetime import date
from random import randint

from educanum.domain.entities.pessoa import Pessoa


class Aluno(Pessoa):
    def __init__(
        self,
        nome,
        email,
        cpf,
        data_nascimento,
        senha_hash,
        id: int | None = None,
        ra: str | None = None,
    ):
        super().__init__(
            id=id,
            nome=nome,
            email=email,
            cpf=cpf,
            senha_hash=senha_hash,
            data_nascimento=data_nascimento,
        )
        self.ra = ra or self._gerar_ra()

    def _gerar_ra(self) -> str:
        ano = date.today()
        semestre = 1 if date.today().month <= 6 else 2
        sufixo = randint(0, 9999)

        return f"{ano}{semestre}{sufixo:04d}"

    def perfil(self) -> str:
        return {
            "tipo": "Aluno",
            "nome": self.nome,
            "ra": self.ra,
        }
