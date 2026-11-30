# Educanum

## Diagrama UML – Educanum

### 1. Núcleo acadêmico

```mermaid
classDiagram
    direction TB

    class Pessoa {
        <<abstract>>
        -nome: str
        -cpf: str
        -email: str
        -dataNascimento: Date
        +perfil() str*
    }
    class Aluno {
        -matricula: str
        +historico() list
    }
    class Professor {
        -titulacao: str
        -departamento: str
        -turmas: list[Turma]
    }
    class Administrador
    class Organizador

    Pessoa <|-- Aluno
    Pessoa <|-- Professor
    Pessoa <|-- Administrador
    Pessoa <|-- Organizador

    class Curso {
        -nome: str
        -grau: str
        -modalidade: str
        -turno: str
        -cargaHoraria: int
        -disciplina: list[Disciplina]
        -limiteCreditos: int
        -coordenador: Professor
    }
    class Disciplina {
        -codigo: str
        -nome: str
        -cargaHoraria: int
        -creditos: int
        -obrigatoria: bool
    }
    class PeriodoLetivo {
        -ano: int
        -semestre: int
        -dataInicio: date
        -dataFim: date
    }
    class Turma {
        -codigo: str
        -capacidade: int
        -vagasTotal: int
        -semestre: str
        -disciplina: Disciplina
        -professor: Professor
        -sala: Sala
        -horarios: list[]
        -listaAlunos: list[Aluno]
        +temVaga() bool
    }
    class HorarioAula {
        -dia: str
        -inicio: time
        -fim: time
        +sobrepoe(outro) bool
    }
    class Sala {
        -codigo: str
        -bloco: str
        -andar: str
        -tipo: str
    }
    class Matricula {
        -estado: EstadoMatricula
        -notaFinal: float
        -frequencia: float
        +trancar()
    }
    class EstadoMatricula {
        <<enumeration>>
        ATIVA
        TRANCADA
        APROVADA
        REPROVADA_NOTA
        REPROVADA_FALTA
        EM_RECUPERACAO
    }
    class Avaliacao {
        -titulo: str
        -tipo: str
        -data: date
        -unidade: int
        -peso: float
    }
    class Nota {
        -valor: float
    }
    class RegistroAula {
        -data: date
        -turma: Turma
        -conteudo: str
        -presencas: list[Presenca]
    }
    class Presenca {
        -matricula: str
        -presenca: bool
    }
    class Notificacao {
        -mensagem: str
        -dataHora: datetime
        -lida: bool
    }

    Curso "1..*" o-- "*" Disciplina : matriz curricular
    Disciplina "*" --> "*" Disciplina : pré-requisitos
    Aluno "*" --> "1" Curso
    PeriodoLetivo "1" <-- "*" Turma
    Disciplina "1" <-- "*" Turma : oferta de
    Professor "1" <-- "*" Turma : ministrada por
    Sala "1" <-- "*" Turma
    Turma "1" *-- "1..*" HorarioAula
    Turma "1" *-- "*" Avaliacao
    Turma "1" *-- "*" RegistroAula
    Turma "1" o-- "*" Matricula
    Aluno "1" <-- "*" Matricula
    Matricula --> EstadoMatricula
    Matricula "1" *-- "*" Nota
    Nota "*" --> "1" Avaliacao
    RegistroAula "1" *-- "*" Presenca
    Presenca "*" --> "1" Matricula
    Pessoa "1" <-- "*" Notificacao : destinatário
```

### 2. Catálogo de eventos

```mermaid
classDiagram
    direction TB

    class Catalogo {
        +pesquisar(filtro) list
    }
    class Evento {
        -titulo: str
        -tipo: str
        -dataHora: datetime
        -local: str
        -vagas: int
        +temVaga() bool
    }
    class Atividade {
        -descricao: str
        -dataInicio: Date
        -dataFIm: Date
        -tipo: str
        -local: str
    }
    class AtividadeOnline {
        -codigoLink: str
    }
    class Inscricao {
        <<abstract>>
        -presenca: bool
        +confirmarPresenca()
    }
    class InscricaoPaga {
        -valor: float
    }
    class InscricaoExclusiva {
        -codigo: str
    }
    class Ingresso {
        -codigo: str
    }
    class Certificado {
        <<abstract>>
        -dataEmissao: date
        -cargaHoraria: int
        -tipoParticipante: str
    }
    class CertificadoEvento
    class CertificadoAtividade

    Catalogo "1" o-- "*" Evento
    Catalogo "1" o-- "*" Curso
    Organizador "1" --> "*" Evento : promove
    Evento "1" *-- "*" Atividade
    Atividade <|-- AtividadeOnline
    Inscricao <|-- InscricaoPaga
    Inscricao <|-- InscricaoExclusiva
    Aluno "1" <-- "*" Inscricao
    Evento "1" <-- "*" Inscricao
    Inscricao "1" *-- "1" Ingresso
    Certificado <|-- CertificadoEvento
    Certificado <|-- CertificadoAtividade
    Certificado "*" --> "1" Inscricao
    CertificadoEvento "*" --> "1" Evento
    CertificadoAtividade "*" --> "1" Atividade
```

### 3. Padrões Strategy, Chain of Responsibility e Template Method

```mermaid
classDiagram
    direction LR

    class CriterioMatricula {
        <<interface>>
        +verificar(aluno, turma)
    }
    CriterioMatricula <|.. CriterioPreRequisito
    CriterioMatricula <|.. CriterioVagas
    CriterioMatricula <|.. CriterioChoqueHorario
    CriterioMatricula <|.. CriterioLimiteCreditos
    CriterioMatricula <|.. CriterioDuplicidade
    MatriculaService o-- "1..*" CriterioMatricula

    class EstrategiaMedia {
        <<interface>>
        +calcular(notas) float
    }
    EstrategiaMedia <|.. MediaAritmetica
    EstrategiaMedia <|.. MediaPonderada
    EstrategiaMedia <|.. MediaComRecuperacao
    Disciplina --> EstrategiaMedia

    class EmissorDocumento {
        <<abstract>>
        +emitir(aluno) str
        #cabecalho() str
        #corpo(aluno) str*
        #rodape() str
    }
    EmissorDocumento <|-- EmissorHistorico
    EmissorDocumento <|-- EmissorDeclaracao
    EmissorDocumento <|-- EmissorDiploma
    EmissorDocumento <|-- EmissorComprovanteMatricula
```

### 4. Serviços, API e persistência

```mermaid
classDiagram
    direction LR

    class API
    class MatriculaService {
        +matricular(aluno, turma)
    }
    class FechamentoService {
        +fecharPeriodo(periodo)
    }
    class LancamentoNotaService {
        +lancarNota()
        +registrarFrequencia()
    }
    class NotificacaoService {
        +notificar(destinatarios, mensagem)
    }
    class InscricaoService {
        +inscrever(aluno, evento)
    }
    class PresencaService {
        +validarPresenca(inscricao)
    }
    class CertificadoService {
        +emitir(inscricao)
    }
    class RepositorioAluno {
        <<interface>>
    }
    class RepositorioTurma {
        <<interface>>
    }
    class RepositorioDisciplina {
        <<interface>>
    }
    class RepositorioEvento {
        <<interface>>
    }

    API ..> MatriculaService
    API ..> FechamentoService
    API ..> LancamentoNotaService
    API ..> InscricaoService
    API ..> PresencaService
    API ..> CertificadoService
    API ..> EmissorDocumento

    MatriculaService ..> RepositorioAluno
    MatriculaService ..> RepositorioTurma
    FechamentoService ..> RepositorioTurma
    FechamentoService ..> RepositorioDisciplina
    FechamentoService ..> NotificacaoService
    LancamentoNotaService ..> RepositorioTurma
    LancamentoNotaService ..> NotificacaoService
    InscricaoService ..> RepositorioEvento
    InscricaoService ..> NotificacaoService
    PresencaService ..> RepositorioEvento
    CertificadoService ..> RepositorioEvento

    RepositorioAluno <|.. RepositorioAlunoMemoria
    RepositorioAluno <|.. RepositorioAlunoSQLite
    RepositorioTurma <|.. RepositorioTurmaMemoria
    RepositorioTurma <|.. RepositorioTurmaSQLite
    RepositorioDisciplina <|.. RepositorioDisciplinaMemoria
    RepositorioDisciplina <|.. RepositorioDisciplinaSQLite
    RepositorioEvento <|.. RepositorioEventoMemoria
    RepositorioEvento <|.. RepositorioEventoSQLite
```

### 5. Padrões Factory e Observer

```mermaid
classDiagram
    direction LR

    class EventoFactory {
        +criar(tipo, dados) Evento
    }
    class InscricaoFactory {
        +criar(tipo, aluno, evento) Inscricao
    }
    class CertificadoFactory {
        +criar(tipo, inscricao) Certificado
    }
    EventoFactory ..> Evento : cria
    InscricaoFactory ..> Inscricao : cria
    CertificadoFactory ..> Certificado : cria
    InscricaoService ..> InscricaoFactory
    CertificadoService ..> CertificadoFactory

    class Observador {
        <<interface>>
        +atualizar(mensagem)
    }
    class NotificacaoService {
        +inscrever(observador)
        +notificar(destinatarios, mensagem)
    }
    Observador <|.. Aluno
    NotificacaoService o-- "*" Observador
    NotificacaoService ..> Notificacao : cria
```
