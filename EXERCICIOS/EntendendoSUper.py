#Sistema Escola

class Escola():
    def __init__(self, nome, idade,status):
        self.nome = nome
        self.idade = idade
        self.status = status

    def Apresentar(self):
        print(f"Meu nome é {self.nome} e tenho {self.idade} anos")

    def verificar_status(self):
        print(f"STATUS: {"ATIVO" if self.status else "INATIVO"}")

class Aluno(Escola):
    def __init__(self,nome,idade,status,ano):
        super().__init__(nome,idade,status)
        self.ano = ano
    def Apresentar(self):
        super().Apresentar()
        print(f"Eu sou aluno da escola Positivo")

class Professor(Escola):
    def __init__(self, nome, idade,status, materia):
        super().__init__(nome , idade,status)
        self.materia = materia

    def Apresentar(self):
        super().Apresentar()
        print(f"Eu sou professor do colegio Positivo")

class Assistente(Escola):
    def __init__(self , nome, idade ,status, bloco):
        super().__init__(nome , idade,status)
        self.bloco = bloco
    def Apresentar(self):
        super().Apresentar()
        print(f"Eu sou assistente do colegio positivo")


a1 = Aluno('Vitor', 18, True, 3)
p1 = Professor('Rodrigo', 43, False, 'Quimica')
as1 = Assistente('Ana', 18, True, 'Bloco E')


a1.Apresentar()
a1.verificar_status()


