from educanum.domain.entities.pessoa import Pessoa


class Aluno(Pessoa):
    def __init__(self, nome, email, cpf, data_nascimento, senha_hash, id, ra: str):
        super().__init__(
            id=id,
            nome=nome,
            email=email,
            cpf=cpf,
            senha_hash=senha_hash,
            data_nascimento=data_nascimento,
        )
        self.ra = ra

    def perfil(self) -> str:
        return {
            "tipo": "Aluno",
            "nome": self.nome,
            "ra": self.ra,
        }
