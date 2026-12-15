class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} їсть")

class Dog(Animal):
    pass

rex = Dog("Рекс")
rex.eat()
print(rex.name)


              
        
