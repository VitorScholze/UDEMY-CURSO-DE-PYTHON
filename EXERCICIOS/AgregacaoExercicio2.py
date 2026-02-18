class Aluno:
    def __init__(self, nome, idade, nota):
        self.nome = nome
        self.idade = idade
        self.nota = nota


class Turma:
    def __init__(self):
        self.alunos = []

    def adicionar_aluno(self, aluno):
        self.alunos.append(aluno)

    def mostrar_alunos(self):
        print("ALUNOS DA TURMA:")
        for aluno in self.alunos:
            print(f"Nome: {aluno.nome} | Idade: {aluno.idade} | Nota: {aluno.nota}")

    def media_turma(self):
        soma = 0
        for aluno in self.alunos:
            soma += aluno.nota
        return soma / len(self.alunos)


# Criando alunos
aluno1 = Aluno("Vitor", 18, 9.5)
aluno2 = Aluno("Heloisa", 18, 8.5)
aluno3 = Aluno("Bruno", 17, 5.8)

# Criando turma
turma = Turma()

# Adicionando alunos
turma.adicionar_aluno(aluno1)
turma.adicionar_aluno(aluno2)
turma.adicionar_aluno(aluno3)

# Mostrando alunos
turma.mostrar_alunos()

# Calculando média
media = turma.media_turma()
print(f"\nMÉDIA DA TURMA: {media:.1f}")
