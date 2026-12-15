from abc import ABC, abstractmethod


class EstrategiaMedia(ABC):
    @staticmethod
    def _validar_notas(notas: list[float]) -> None:
        if not isinstance(notas, list) or len(notas) == 0:
            raise ValueError("A lista de notas deve conter ao menos uma nota.")

        for nota in notas:
            if isinstance(nota, bool) or not isinstance(nota, (int, float)):
                raise TypeError("Todas as notas devem ser valores numéricos.")
            if nota < 0.0 or nota > 10.0:
                raise ValueError("As notas devem estar entre 0.0 e 10.0.")

    @abstractmethod
    def calcular(self, notas: list[float]) -> float:
        pass


class MediaAritmetica(EstrategiaMedia):
    def calcular(self, notas: list[float]) -> float:
        self._validar_notas(notas)
        return sum(notas) / len(notas)


class MediaPonderada(EstrategiaMedia):
    def __init__(self, pesos: list[float] | None = None) -> None:
        if pesos is not None:
            if not isinstance(pesos, list) or len(pesos) == 0:
                raise ValueError("A lista de pesos não pode ser vazia.")
            for peso in pesos:
                if isinstance(peso, bool) or not isinstance(peso, (int, float)):
                    raise TypeError("Os pesos devem ser valores numéricos.")
                if peso <= 0:
                    raise ValueError("Os pesos devem ser maiores que zero.")
        self._pesos = list(pesos) if pesos is not None else None

    @property
    def pesos(self) -> list[float] | None:
        return list(self._pesos) if self._pesos is not None else None

    def calcular(self, notas: list[float]) -> float:
        self._validar_notas(notas)

        if self._pesos is None:
            return sum(notas) / len(notas)

        if len(self._pesos) != len(notas):
            raise ValueError("A quantidade de pesos deve ser igual à de notas.")

        soma_ponderada = sum(
            nota * peso for nota, peso in zip(notas, self._pesos, strict=True)
        )
        return soma_ponderada / sum(self._pesos)


class MediaComRecuperacao(EstrategiaMedia):
    def __init__(self, media_minima: float = 7.0) -> None:
        if isinstance(media_minima, bool) or not isinstance(media_minima, (int, float)):
            raise TypeError("A média mínima deve ser um valor numérico.")
        if media_minima < 0.0 or media_minima > 10.0:
            raise ValueError("A média mínima deve estar entre 0.0 e 10.0.")
        self._media_minima = float(media_minima)

    @property
    def media_minima(self) -> float:
        return self._media_minima

    def calcular(
        self,
        notas: list[float],
        nota_recuperacao: float | None = None,
    ) -> float:
        self._validar_notas(notas)
        media_parcial = sum(notas) / len(notas)

        if media_parcial >= self._media_minima or nota_recuperacao is None:
            return media_parcial

        if isinstance(nota_recuperacao, bool) or not isinstance(
            nota_recuperacao, (int, float)
        ):
            raise TypeError("A nota de recuperação deve ser um valor numérico.")
        if nota_recuperacao < 0.0 or nota_recuperacao > 10.0:
            raise ValueError("A nota de recuperação deve estar entre 0.0 e 10.0.")

        return (media_parcial + nota_recuperacao) / 2
