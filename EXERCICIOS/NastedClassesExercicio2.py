class Garagem():
    def __init__(self,nome):
        self.nome = nome
        self.carro = []
        self.moto = []

    def adicionar_carro(self,modelo,portas):
        carro = self.Carro(modelo ,portas)
        self.carro.append(carro)

    def adicionar_motos(self,modelo,cilindradas):
        moto = self.Moto(modelo , cilindradas)
        self.moto.append(moto)

    def mostrar_garagem(self):
        print(f"NOME DA GARAGEM{self.nome}")

        print("CARROS DA GARAGEM:")
        for carro in self.carro:
            carro.mostrar_carro()

        print("MOTOS DA GARAGEM:")
        for moto in self.moto:
            moto.mostrar_moto()

    class Carro():
        def __init__(self, modelo, portas):
            self.modelo = modelo
            self.portas = portas

        def mostrar_carro(self):
            print(f"INFO DO CARRO:{self.modelo} e tem {self.portas} portas.")


    class Moto():
        def __init__(self,modelo,cilindradas):
            self.modelo= modelo
            self.cilindradas = cilindradas

        def mostrar_moto(self):
            print(f"INFO DA MOTO:{self.modelo} e tem {self.cilindradas} cilindradas;")

garagem1 = Garagem("CAR - CAVERNA")
garagem1.adicionar_carro('Ferrari 458 Spider', 2)
garagem1.adicionar_carro('Ford Mustang MACH 1' , 2)
garagem1.adicionar_carro("Porsche CAyenne Turbo GT", 4)
garagem1.adicionar_motos('HONDA CB 1000', 650)
garagem1.adicionar_motos("BMW R1250" , 1250)

garagem1.mostrar_garagem()