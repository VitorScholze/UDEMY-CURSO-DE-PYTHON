#Polimorfismo

class Cachorro():
    def acao(self):
        print("AU - AU")


class Gato():
    def acao(self):
        print("MIAU")


animais = [Cachorro(), Gato()]

for i in animais:
    i.acao()