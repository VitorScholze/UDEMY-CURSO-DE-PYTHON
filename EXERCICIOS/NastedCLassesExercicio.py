class Garagem():
    def __init__(self, nome, carro_modelo, carro_portas, moto_modelo, moto_cilindrada):
        self.nome = nome
        self.carro = self.Carro(carro_modelo , carro_portas)
        self.moto = self.Moto(moto_modelo , moto_cilindrada)

    def mostrar_garagem(self):
        print(f"Nome da Garagem{self.nome}")
        self.carro.mostrar_carro()
        self.moto.mostrar_moto()

    class Carro():
        def __init__(self, modelo , portas):
            self.modelo = modelo
            self.portas = portas

        def mostrar_carro(self):
            print(f"INFO DO CARRO: {self.modelo} - {self.portas} portas")

    class Moto():
        def __init__(self, modelo , cilindradas):
            self.modelo = modelo
            self.cilindradas = cilindradas

        def mostrar_moto(self):
            print(f"INFO DA MOTO: {self.modelo} - {self.cilindradas} cilindradas")


garagem1 = Garagem("CAR-CAVERNA", 'FERRARI 458 SPIDER', 2, 'CB 1000', 900)
garagem1.mostrar_garagem()
