class Animal:
    def __init__(self, nome, cor, especie):
        self.nome = nome
        self.cor = cor
        self.especie = especie

    def apresentar(self):
        print(f"Eu sou o {self.especie} chamado {self.nome}")

class Gato(Animal):
    def emitir_som(self):
        print("Miau!!!")

class Cachorro(Animal):
    def emitir_som(self):
        print("Au- Au")

class Elefante(Animal):
    def emitir_som(self):
        print("PRUUUAN")

gato1 = Gato("Felix" , " Branco" , "Persa")
gato1.apresentar()
gato1.emitir_som()
print()
cachorro1 = Cachorro("Bob" , "Branco" , "Labrador")
cachorro1.apresentar()
cachorro1.emitir_som()
print()
elefante1 = Elefante("Nego" , "Marrom" , "Elefante Africano")
elefante1.apresentar()
elefante1.emitir_som()
