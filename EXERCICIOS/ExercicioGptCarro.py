class Veiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def exibir_info(self):
        print(f"Marca do veículo:{self.marca}")
        print(f"Modelo do veículo: {self.modelo}")

class Carro(Veiculo):
    def __init__ (self, marca, modelo, portas):
        super().__init__(marca , modelo)
        self.portas=  portas

    def exibir_info(self):
        super().exibir_info()
        print(f"Portas do veículo:{self.portas}")

class Moto(Veiculo):
    def __init__(self, marca, modelo, cilindrada):
        super().__init__(marca,modelo)
        self.cilindrada = cilindrada

    def exibir_info(self):
        super().exibir_info()
        print(f"Clindradas da moto:{self.cilindrada}")

print("INNFORMAÇOES DO VEICULO:")
veiculo1 = Veiculo("BMW" , " M3 COMPRETITION")
veiculo1.exibir_info()
print("INFORMAÇOES DO CARRO:")
carro1 = Carro("Ferrari", "F430 F1", 2)
carro1.exibir_info()
print("INFORMAÇOES DA MOTO:")
moto1 = Moto("Honda" , "CB 1000" , 900)
moto1.exibir_info()

