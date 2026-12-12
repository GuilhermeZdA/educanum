import re
from abc import ABC, abstractmethod
from datetime import date


class Pessoa(ABC):
    _PADRAO_EMAIL = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")

    def __init__(
        self,
        nome: str,
        email: str,
        cpf: str,
        senha_hash: str,
        data_nascimento: date,
        id: int | None = None,
    ):
        self._id = id
        self.nome = nome
        self.email = email
        self._cpf = self._limpar_e_validar_cpf(cpf)
        self.senha_hash = senha_hash
        self.data_nascimento = data_nascimento

    @property
    def id(self) -> int:
        return self._id

    @property
    def nome(self) -> str:
        return self._nome

    @nome.setter
    def nome(self, novo_nome: str):
        if isinstance(novo_nome, str):
            novo_nome = novo_nome.strip() 
            espaco = "  " 
            if not espaco in novo_nome and len(novo_nome) > 0:
                self._nome = novo_nome
            else:
                raise ValueError("Erro! Há muitos espaços vazios entre seu nome")
        else:
            raise TypeError("Erro! O tipo requisitado é str")

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, valor):
        if not isinstance(valor, str):
            raise ValueError("Email deve ser uma string!")

        valor = valor.strip().lower()

        if len(valor) > 254 or not self._PADRAO_EMAIL.match(valor):
            raise ValueError("Email fora dos padrões!")

        self._email = valor

    @property
    def cpf(self) -> str:
        return self._cpf

    @property
    def idade(self) -> int:
        hoje = date.today()
        return (
            hoje.year
            - self.data_nascimento.year
            - (
                (hoje.month, hoje.day)
                < (self.data_nascimento.month, self.data_nascimento.day)
            )
        )

    def _limpar_e_validar_cpf(self, cpf: str) -> str:
        cpf_limpo = "".join(filter(str.isdigit, cpf))

        if not self._validar_cpf(cpf_limpo):
            raise ValueError("CPF inválido.")

        return cpf_limpo

    @staticmethod
    def _validar_cpf(cpf: str) -> bool:
        if not cpf or len(cpf) != 11 or cpf == cpf[0] * 11:
            return False

        def calcular_digito(parcial: str) -> str:
            pesos = range(len(parcial) + 1, 1, -1)
            resto = sum(int(d) * p for d, p in zip(parcial, pesos, strict=True)) % 11
            return str(0 if resto < 2 else 11 - resto)

        d1 = calcular_digito(cpf[:9])
        d2 = calcular_digito(cpf[:9] + d1)

        return cpf[9:] == d1 + d2

    @abstractmethod
    def perfil(self) -> dict:
        pass
