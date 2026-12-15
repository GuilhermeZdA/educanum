from educanum.domain.entities.disciplina import Disciplina
from educanum.domain.repositories.disciplina_repository import DisciplinaRepository
from educanum.domain.strategies.estrategia_media import EstrategiaMedia


class CadastrarDisciplinaService:
    def __init__(self, repository: DisciplinaRepository) -> None:
        self.repository = repository

    def cadastrar(
        self,
        codigo: str,
        nome: str,
        carga_horaria: int,
        creditos: int,
        curso_codigo: str,
        estrategia_media: EstrategiaMedia | None = None,
        codigos_pre_requisitos: list[str] | None = None,
        obrigatoria: bool = True,
    ) -> Disciplina:
        if not isinstance(codigo, str) or not codigo.strip():
            raise ValueError("O código da disciplina não pode ser vazio.")

        if self.repository.buscar_por_codigo(codigo) is not None:
            raise ValueError(f"Disciplina '{codigo.strip().upper()}' já cadastrada.")

        pre_requisitos: list[Disciplina] = []
        for codigo_pre in codigos_pre_requisitos or []:
            if not isinstance(codigo_pre, str) or not codigo_pre.strip():
                raise ValueError("Código de pré-requisito inválido.")
            disciplina_pre = self.repository.buscar_por_codigo(codigo_pre)
            if disciplina_pre is None:
                raise ValueError(
                    f"Pré-requisito '{codigo_pre.strip().upper()}' não encontrado."
                )
            pre_requisitos.append(disciplina_pre)

        disciplina = Disciplina(
            codigo=codigo,
            nome=nome,
            carga_horaria=carga_horaria,
            creditos=creditos,
            curso_codigo=curso_codigo,
            estrategia_media=estrategia_media,
            pre_requisitos=pre_requisitos,
            obrigatoria=obrigatoria,
        )

        self.repository.salvar(disciplina)

        return disciplina
