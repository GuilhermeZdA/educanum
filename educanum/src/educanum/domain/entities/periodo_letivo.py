from datetime import date, datetime


class PeriodoLetivo:
    def __init__(
        self,
        ano: int,
        semestre: int,
        data_inicio: date,
        data_fim: date,
        aberto: bool = True,
        id: int | None = None,
    ):
        self._id = id
        self._data_inicio: date | None = None
        self._data_fim: date | None = None

        self.ano = ano
        self.semestre = semestre
        self.data_inicio = data_inicio
        self.data_fim = data_fim
        self.aberto = aberto

    @property
    def id(self) -> int | None:
        return self._id

    @property
    def ano(self) -> int:
        return self._ano

    @ano.setter
    def ano(self, valor: int) -> None:
        if isinstance(valor, bool) or not isinstance(valor, int):
            raise TypeError("O ano deve ser um número inteiro.")
        if valor < 2000 or valor > 2100:
            raise ValueError("O ano do período letivo está fora da faixa permitida.")
        self._ano = valor

    @property
    def semestre(self) -> int:
        return self._semestre

    @semestre.setter
    def semestre(self, valor: int) -> None:
        if isinstance(valor, bool) or not isinstance(valor, int):
            raise TypeError("O semestre deve ser um número inteiro.")
        if valor not in (1, 2):
            raise ValueError("O semestre deve ser 1 ou 2.")
        self._semestre = valor

    @property
    def data_inicio(self) -> date:
        return self._data_inicio

    @data_inicio.setter
    def data_inicio(self, valor: date) -> None:
        if isinstance(valor, datetime) or not isinstance(valor, date):
            raise TypeError("data_inicio deve ser uma instância de datetime.date.")
        if self._data_fim is not None and valor >= self._data_fim:
            raise ValueError("A data de início deve ser anterior à data de fim.")
        self._data_inicio = valor

    @property
    def data_fim(self) -> date:
        return self._data_fim

    @data_fim.setter
    def data_fim(self, valor: date) -> None:
        if isinstance(valor, datetime) or not isinstance(valor, date):
            raise TypeError("data_fim deve ser uma instância de datetime.date.")
        if self._data_inicio is not None and valor <= self._data_inicio:
            raise ValueError("A data de fim deve ser posterior à data de início.")
        self._data_fim = valor

    @property
    def aberto(self) -> bool:
        return self._aberto

    @aberto.setter
    def aberto(self, valor: bool) -> None:
        if not isinstance(valor, bool):
            raise TypeError("O status 'aberto' deve ser um booleano.")
        self._aberto = valor

    @property
    def codigo(self) -> str:
        return f"{self.ano}.{self.semestre}"

    def fechar(self) -> None:
        self._aberto = False
