#Biblioteca de Livros Agregaçoes

class Livro:
    def __init__(self,livro,paginas):
        self.livro = livro
        self.paginas = paginas

class Biblioteca():
    def __init__(self):
        self.livros = []

    def adicionar_livros(self, livros):
        self.livros.append(livros)

    def mostrar_livro(self):
        for i in self.livros:
            print(f"NOME DO LIVRO:{i.livro} - QUANTIDADE DE PAGINAS:{i.paginas}")



livro1 = Livro("Peppa Pig", 56)
livro2 = Livro("Velozes e Furiosos", 167)
livro3 = Livro('Bananas de pijamas', 212)

biblioteca= Biblioteca()
biblioteca.adicionar_livros(livro1)
biblioteca.adicionar_livros(livro2)
biblioteca.adicionar_livros(livro3)

biblioteca.mostrar_livro()



