from datetime import date

import pytest

from educanum.application.services.cadastro_organizador import (
    CadastroOrganizadorService,
)
from educanum.domain.entities.organizador import Organizador
from educanum.infrastructure.memory.memory_organizador_repository import (
    MemoryOrganizadorRepository,
)


def test_cadastrar_organizador_valido():
    repo = MemoryOrganizadorRepository()
    service = CadastroOrganizadorService(repo)

    organizador = service.cadastrar(
        "Ana Silva", "ana@gmail.com", "12345678909", date(2000, 5, 15), "Senha@123"
    )

    assert isinstance(organizador, Organizador)
    assert organizador.nome == "Ana Silva"
    assert organizador.email == "ana@gmail.com"
    assert organizador.cpf == "12345678909"
    assert organizador.perfil() == {"tipo": "Organizador", "nome": "Ana Silva"}
    assert repo.buscar_por_cpf("12345678909") is organizador


def test_nao_deve_cadastrar_cpf_duplicado():
    repo = MemoryOrganizadorRepository()
    service = CadastroOrganizadorService(repo)

    service.cadastrar(
        "Ana Silva", "ana@gmail.com", "12345678909", date(2000, 5, 15), "Senha@123"
    )

    with pytest.raises(ValueError, match="CPF já cadastrado"):
        service.cadastrar(
            "Carlos Souza",
            "carlos@gmail.com",
            "12345678909",
            date(1995, 3, 10),
            "Senha@123",
        )


def test_nao_deve_cadastrar_email_duplicado():
    repo = MemoryOrganizadorRepository()
    service = CadastroOrganizadorService(repo)

    service.cadastrar(
        "Ana Silva", "ana@gmail.com", "12345678909", date(2000, 5, 15), "Senha@123"
    )

    with pytest.raises(ValueError, match="Email já cadastrado"):
        service.cadastrar(
            "Carlos Souza",
            "ana@gmail.com",
            "98765432100",
            date(1995, 3, 10),
            "Senha@123",
        )


def test_nao_deve_cadastrar_senha_curta():
    repo = MemoryOrganizadorRepository()
    service = CadastroOrganizadorService(repo)

    with pytest.raises(ValueError):
        service.cadastrar(
            "Ana Silva", "ana@gmail.com", "12345678909", date(2000, 5, 15), "Abc@12"
        )


def test_nao_deve_cadastrar_senha_sem_maiuscula():
    repo = MemoryOrganizadorRepository()
    service = CadastroOrganizadorService(repo)

    with pytest.raises(ValueError):
        service.cadastrar(
            "Ana Silva", "ana@gmail.com", "12345678909", date(2000, 5, 15), "abcdef@12"
        )


def test_nao_deve_cadastrar_senha_sem_numero():
    repo = MemoryOrganizadorRepository()
    service = CadastroOrganizadorService(repo)

    with pytest.raises(ValueError):
        service.cadastrar(
            "Ana Silva", "ana@gmail.com", "12345678909", date(2000, 5, 15), "Abcdefgh@"
        )


def test_nao_deve_cadastrar_senha_sem_especial():
    repo = MemoryOrganizadorRepository()
    service = CadastroOrganizadorService(repo)

    with pytest.raises(ValueError):
        service.cadastrar(
            "Ana Silva", "ana@gmail.com", "12345678909", date(2000, 5, 15), "Abcdefg12"
        )


def test_nao_deve_cadastrar_data_nascimento_futura():
    repo = MemoryOrganizadorRepository()
    service = CadastroOrganizadorService(repo)

    with pytest.raises(ValueError, match="Data de nascimento inválida."):
        service.cadastrar(
            "Ana Silva", "ana@gmail.com", "12345678909", date(2099, 1, 1), "Senha@123"
        )
