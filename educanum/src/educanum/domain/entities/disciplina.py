from educanum.domain.strategies.estrategia_media import (
    EstrategiaMedia,
    MediaAritmetica,
    MediaComRecuperacao,
)


class Disciplina:
    def __init__(
        self,
        codigo: str,
        nome: str,
        carga_horaria: int,
        creditos: int,
        curso_codigo: str,
        estrategia_media: EstrategiaMedia | None = None,
        pre_requisitos: list["Disciplina"] | None = None,
        obrigatoria: bool = True,
        id: int | None = None,
    ) -> None:
        self._id = id
        self.codigo = codigo
        self.nome = nome
        self.carga_horaria = carga_horaria
        self.creditos = creditos
        self.curso_codigo = curso_codigo
        self.estrategia_media = (
            estrategia_media if estrategia_media is not None else MediaAritmetica()
        )
        self.obrigatoria = obrigatoria
        self._pre_requisitos: list[Disciplina] = []

        if pre_requisitos is not None:
            for disciplina in pre_requisitos:
                self.adicionar_pre_requisito(disciplina)

    @property
    def id(self) -> int | None:
        return self._id

    @property
    def codigo(self) -> str:
        return self._codigo

    @codigo.setter
    def codigo(self, valor: str) -> None:
        if not isinstance(valor, str):
            raise TypeError("O código da disciplina deve ser uma string.")
        codigo_limpo = valor.strip().upper()
        if not codigo_limpo:
            raise ValueError("O código da disciplina não pode ser vazio.")
        self._codigo = codigo_limpo

    @property
    def nome(self) -> str:
        return self._nome

    @nome.setter
    def nome(self, valor: str) -> None:
        if not isinstance(valor, str):
            raise TypeError("O nome da disciplina deve ser uma string.")
        nome_limpo = valor.strip()
        if not nome_limpo or "  " in nome_limpo:
            raise ValueError("Nome da disciplina inválido.")
        self._nome = nome_limpo

    @property
    def carga_horaria(self) -> int:
        return self._carga_horaria

    @carga_horaria.setter
    def carga_horaria(self, valor: int) -> None:
        if isinstance(valor, bool) or not isinstance(valor, int):
            raise TypeError("A carga horária deve ser um número inteiro.")
        if valor <= 0:
            raise ValueError("A carga horária deve ser maior que zero.")
        self._carga_horaria = valor

    @property
    def creditos(self) -> int:
        return self._creditos

    @creditos.setter
    def creditos(self, valor: int) -> None:
        if isinstance(valor, bool) or not isinstance(valor, int):
            raise TypeError("Os créditos devem ser um número inteiro.")
        if valor <= 0:
            raise ValueError("Os créditos devem ser maiores que zero.")
        self._creditos = valor

    @property
    def curso_codigo(self) -> str:
        return self._curso_codigo

    @curso_codigo.setter
    def curso_codigo(self, valor: str) -> None:
        if not isinstance(valor, str):
            raise TypeError("O código do curso deve ser uma string.")
        curso_limpo = valor.strip().upper()
        if not curso_limpo:
            raise ValueError("A disciplina deve estar vinculada a um curso.")
        self._curso_codigo = curso_limpo

    @property
    def estrategia_media(self) -> EstrategiaMedia:
        return self._estrategia_media

    @estrategia_media.setter
    def estrategia_media(self, valor: EstrategiaMedia) -> None:
        if not isinstance(valor, EstrategiaMedia):
            raise TypeError(
                "A estratégia de média deve ser uma instância de EstrategiaMedia."
            )
        self._estrategia_media = valor

    @property
    def obrigatoria(self) -> bool:
        return self._obrigatoria

    @obrigatoria.setter
    def obrigatoria(self, valor: bool) -> None:
        if not isinstance(valor, bool):
            raise TypeError("O campo 'obrigatoria' deve ser um booleano.")
        self._obrigatoria = valor

    @property
    def pre_requisitos(self) -> list["Disciplina"]:
        return list(self._pre_requisitos)

    def adicionar_pre_requisito(self, disciplina: "Disciplina") -> None:
        if not isinstance(disciplina, Disciplina):
            raise TypeError("O pré-requisito deve ser uma instância de Disciplina.")
        if disciplina.codigo == self.codigo:
            raise ValueError("Uma disciplina não pode ser pré-requisito de si mesma.")
        if any(item.codigo == disciplina.codigo for item in self._pre_requisitos):
            raise ValueError("Pré-requisito já adicionado à disciplina.")
        self._pre_requisitos.append(disciplina)

    def cumpre_pre_requisitos(self, codigos_aprovados: set[str] | list[str]) -> bool:
        aprovadas = {codigo.strip().upper() for codigo in codigos_aprovados}
        return all(pre.codigo in aprovadas for pre in self._pre_requisitos)

    def calcular_media(
        self,
        notas: list[float],
        nota_recuperacao: float | None = None,
    ) -> float:
        if isinstance(self._estrategia_media, MediaComRecuperacao):
            return self._estrategia_media.calcular(
                notas, nota_recuperacao=nota_recuperacao
            )
        return self._estrategia_media.calcular(notas)
