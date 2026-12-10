class Pessoa: #classe mãe
    def __init__(self, nome, idade, cpf, ra):
        self.nome = nome
        self.idade = idade
        self.cpf = cpf
        self.ra = ra
    def __str__(self): #mostra todos os dados de Pessoa
        return f"{self.nome}, {self.idade}, {self.cpf}, {self.ra}"
class Aluno(Pessoa): #classe filha
    def __init__(self, nome, idade, cpf, ra):
        super().__init__(nome, idade, cpf, ra)
    def saudacao(self):
        print("Boa tarde!")    
class Professor(Pessoa): #classe filha
    def __init__(self, nome, idade, cpf, ra):   
        super().__init__(nome, idade, cpf, ra)
    def saudacao(self):
        print("Boa noite!")   
class Funcionario(Pessoa): #classe filha
    def __init__(self, nome, idade, cpf, ra):
        super().__init__(nome, idade, cpf, ra)
    def saudacao(self):
        print("Olá!")
aluno1 = Aluno("Arthur", "20", "123-456-789-10", "111111")
aluno2 = Aluno("João", "19", "123-456-789-20", "111112")
aluno3 = Aluno("Maria", "22", "123-456-789-30", "111113")
prof1 = Professor("Gabriel", "30", "456-789-123-40", "")
prof2 = Professor("Raphael", "29", "456-789-800-70", "")
prof3 = Professor("Vinícius", "33", "456-789-500-50", "")
func1 = Funcionario("Marcos", "31", "789-000-123-20", "")
func2 = Funcionario("Carlos", "40", "789-123-000-30", "")
func3 = Funcionario("Alberto", "36", "789-456-000-70", "")
func4 = Funcionario("Matias", "26", "789-645-300-10", "")
print(aluno1)
print(aluno2)
print(aluno3)
print(prof1)
print(prof2)
print(prof3)
print(func1)
print(func2)
print(func3)
print(func4)
aluno1.saudacao()
prof1.saudacao()
func1.saudacao()
