# Herança Multipla

#Classes Pai

class Predador():
    def cacando(self):
        print("Este animal esta caçando!")

class Presa():
    def fugindo(self):
        print("Este animal esta sendo caçado!")

#Classses Filho
class Coelho(Presa):
    pass

class Tigre(Predador):
    pass

class Golfinho(Predador, Presa):
    pass

print("Coelho:")
coelho1 = Coelho()
coelho1.fugindo()

print("Tigre:")
tigre1= Tigre()
tigre1.cacando()

print("Golfinho:")
golfinho1 = Golfinho()
golfinho1.cacando()
golfinho1.fugindo( )

