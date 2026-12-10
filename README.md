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
        +saudacao() Boa tarde!
    }

    class Professor {
        +__init__(nome, idade, cpf, ra)
        +saudacao() Boa noite!
    }

    class Funcionario {
        +__init__(nome, idade, cpf, ra)
        +saudacao() Olá!
    }

    Pessoa <|-- Aluno
    Pessoa <|-- Professor
    Pessoa <|-- Funcionario

   