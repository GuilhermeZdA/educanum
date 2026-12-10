import pytest

from educanum.domain.entities.pessoa import Pessoa



# Verificando se tudo esta funcionando
def test_cria_pessoa_com_dados_validos():
    pessoa = Pessoa("Ana", 20)
    assert pessoa.nome == "Ana"
    assert pessoa.idade == 20


def test_nome_vazio_levanta_erro():
    with pytest.raises(ValueError):
        Pessoa("   ", 20)


def test_idade_negativa_levanta_erro():
    with pytest.raises(ValueError):
        Pessoa("Ana", -1)


def test_fazer_aniversario_incrementa_idade():
    pessoa = Pessoa("Ana", 17)
    pessoa.fazer_aniversario()
    assert pessoa.idade == 18


def test_maior_de_idade():
    assert Pessoa("Ana", 18).eh_maior_de_idade() is True
    assert Pessoa("Bia", 17).eh_maior_de_idade() is False


def test_str():
    assert str(Pessoa("Ana", 20)) == "Ana, 20 anos"
