from datetime import date

import pytest

from educanum.application.services.cadastro_aluno import CadastroAlunoService
from educanum.infrastructure.memory.memory_aluno_repository import MemoryAlunoRepository


@pytest.fixture
def dados_validos_aluno() -> dict:
    return {
        "nome": "Ana Maria Silva",
        "email": "ana.silva@gmail.com",
        "cpf": "12345678909",
        "data_nascimento": date(2000, 5, 15),
        "senha": "A123a#@asd",
    }


@pytest.fixture
def service() -> CadastroAlunoService:
    return CadastroAlunoService(MemoryAlunoRepository())


def test_cadastra_aluno_com_dados_validos(service, dados_validos_aluno):
    aluno = service.cadastrar(**dados_validos_aluno)

    assert aluno.nome == "Ana Maria Silva"
    assert aluno.email == "ana.silva@gmail.com"
    assert aluno.cpf == "12345678909"
    assert aluno.data_nascimento == date(2000, 5, 15)


@pytest.mark.parametrize(
    "nome",
    ["Ana", "José da Silva", "Maria de Fátima Oliveira Santos", "João D'Ávila"],
)
def test_cadastra_aluno_com_nomes_variados(service, dados_validos_aluno, nome):
    dados_validos_aluno["nome"] = nome

    aluno = service.cadastrar(**dados_validos_aluno)

    assert aluno.nome == nome


@pytest.mark.parametrize(
    "email, esperado",
    [
        ("  ANA@GMAIL.COM  ", "ana@gmail.com"),
        ("Usuario@Outlook.com", "usuario@outlook.com"),
    ],
)
def test_normaliza_email(service, dados_validos_aluno, email, esperado):
    dados_validos_aluno["email"] = email

    aluno = service.cadastrar(**dados_validos_aluno)

    assert aluno.email == esperado


@pytest.mark.parametrize(
    "nome_invalido",
    ["", "   ", None],
    ids=["vazio", "so_espacos", "none"],
)
def test_rejeita_nome_invalido(service, dados_validos_aluno, nome_invalido):
    dados_validos_aluno["nome"] = nome_invalido

    with pytest.raises((ValueError, TypeError)):
        service.cadastrar(**dados_validos_aluno)


@pytest.mark.parametrize(
    "email_invalido",
    [
        "semarroba.com",
        "@gmail.com",
        "ana@",
        "ana@@gmail.com",
        "ana silva@gmail.com",
        "",
    ],
)
def test_rejeita_email_invalido(service, dados_validos_aluno, email_invalido):
    dados_validos_aluno["email"] = email_invalido

    with pytest.raises(ValueError):
        service.cadastrar(**dados_validos_aluno)


@pytest.mark.parametrize(
    "cpf_invalido",
    ["123", "11111111111", "12345678900", "abcdefghijk", "", "123456789091"],
    ids=["curto", "digitos_repetidos", "dv_errado", "letras", "vazio", "longo"],
)
def test_rejeita_cpf_invalido(service, dados_validos_aluno, cpf_invalido):
    dados_validos_aluno["cpf"] = cpf_invalido

    with pytest.raises(ValueError):
        service.cadastrar(**dados_validos_aluno)


@pytest.mark.parametrize(
    "senha_invalida",
    [
        "A1a#",
        "a123a#@asd",
        "A123A#@ASD",
        "Aaaaa#@asd",
        "A123aasdasd",
        "",
    ],
    ids=[
        "curta",
        "sem_maiuscula",
        "sem_minuscula",
        "sem_numero",
        "sem_especial",
        "vazia",
    ],
)
def test_rejeita_senha_fraca(service, dados_validos_aluno, senha_invalida):
    dados_validos_aluno["senha"] = senha_invalida

    with pytest.raises(ValueError):
        service.cadastrar(**dados_validos_aluno)


@pytest.mark.parametrize(
    "data_invalida",
    [date(2999, 1, 1), date.today()],
    ids=["futuro", "hoje"],
)
def test_rejeita_data_nascimento_invalida(service, dados_validos_aluno, data_invalida):
    dados_validos_aluno["data_nascimento"] = data_invalida

    with pytest.raises(ValueError):
        service.cadastrar(**dados_validos_aluno)


def test_rejeita_cpf_duplicado(service, dados_validos_aluno):
    service.cadastrar(**dados_validos_aluno)

    outro = {**dados_validos_aluno, "email": "outro@gmail.com"}
    with pytest.raises(ValueError):
        service.cadastrar(**outro)


def test_rejeita_email_duplicado(service, dados_validos_aluno):
    service.cadastrar(**dados_validos_aluno)

    outro = {**dados_validos_aluno, "cpf": "52998224725"}
    with pytest.raises(ValueError):
        service.cadastrar(**outro)
