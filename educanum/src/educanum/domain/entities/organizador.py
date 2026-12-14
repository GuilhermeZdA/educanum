from educanum.domain.entities.pessoa import Pessoa


class Organizador(Pessoa):
    def perfil(self) -> dict:
        return {
            "tipo": "Organizador",
            "nome": self.nome,
        }
