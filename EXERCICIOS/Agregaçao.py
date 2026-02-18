class Motor():
    def __init__(self ,marca, potencia):
        self.marca = marca
        self.potencia = potencia

class Carro():
    def __init__(self):
        self.motores = []

    def adicionar_motor(self,motor):
        self.motores.append(motor) #append seria acrescentar

    def listar_motores(self):
        for motor in self.motores:
            print(f"MARCA:{motor.marca}, POTENCIA: {motor.potencia} hp")

#Criando os Motores(objetos)
motor_v6 = Motor('Ford', 300)
motor_v8 = Motor('Ferrari', 547)
motor_v12 = Motor('Lamborghini', 750)
#Criar o carro e botar o motor nele
carro = Carro()
carro.adicionar_motor(motor_v6)
carro.adicionar_motor(motor_v8)
carro.adicionar_motor(motor_v12)
#Listar os motores
carro.listar_motores()