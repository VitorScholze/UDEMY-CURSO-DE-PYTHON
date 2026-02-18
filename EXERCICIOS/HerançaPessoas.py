class Pessoa:
    def __init__ (self , nome, idade):
        self.nome = nome
        self.idade = idade

    def apresentar(self):
        print(f"Olá, meu nome é {self.nome} e tenho {self.idade} de idade")

class Funcionario(Pessoa):
    def __init__ (self, nome, idade, cargo):
        super().__init__(nome , idade)
        self.cargo = cargo

    def trabalhar(self):
        print(f"{self.nome} esta trabalhando como {self.cargo}.")


class Cliente(Pessoa):
    def __init__ (self, nome, idade, saldo):
        super().__init__(nome , idade)
        self.saldo= saldo

    def comprar(self, valor_compra):
        if valor_compra <=self.saldo:
            self.saldo -= valor_compra
            print(f"A sua compra de {valor_compra} reais foi aprovada, seu saldo atual é {self.saldo} reais")
        else:
            print("Saldo indisponivel")

f1 = Funcionario('Maria', 38 , 'Gerente de contas')
f1.trabalhar()
f1.apresentar()
print()

print("INFORMAÇÕES DE CLIENTES:")
c1 = Cliente('Artur', 16, 200)
c1.apresentar()
c1.comprar(30)