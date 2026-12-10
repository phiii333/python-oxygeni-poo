# Diagrama de Classes

```mermaid
classDiagram
    class Pessoa {
        +nome
        +idade
        +cpf
        +ra
        +__init__(nome, idade, cpf, ra)
        +__str__() str
    }

    class Aluno {
        +__init__(nome, idade, cpf, ra)
        +saudacao() str
    }

    class Professor {
        +__init__(nome, idade, cpf, ra)
        +saudacao() str
    }

    class Funcionario {
        +__init__(nome, idade, cpf, ra)
        +saudacao() str
    }

    note for Aluno "saudacao() retorna: Boa tarde!"
    note for Professor "saudacao() retorna: Boa noite!"
    note for Funcionario "saudacao() retorna: Olá!"

    Pessoa <|-- Aluno
    Pessoa <|-- Professor
    Pessoa <|-- Funcionario
```
