# Verificando se os estes estão funcionando
class Pessoa:
    def __init__(self, nome: str, idade: int) -> None:
        self.nome = nome
        self.idade = idade

    @property
    def nome(self) -> str:
        return self._nome

    @nome.setter
    def nome(self, valor: str) -> None:
        if not valor.strip():
            raise ValueError("Nome não pode ser vazio")
        self._nome = valor.strip()

    @property
    def idade(self) -> int:
        return self._idade

    @idade.setter
    def idade(self, valor: int) -> None:
        if valor < 0:
            raise ValueError("Idade não pode ser negativa")
        self._idade = valor

    def fazer_aniversario(self) -> None:
        self._idade += 1

    def eh_maior_de_idade(self) -> bool:
        return self._idade >= 18

    def __str__(self) -> str:
        return f"{self._nome}, {self._idade} anos"
