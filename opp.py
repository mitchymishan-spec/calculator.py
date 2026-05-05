# class cat:
#     sound = "meows"
# cat1 = cat()
# print(cat1.sound)

class person:
    def __init__ (self, firstname, secondname):
        self.firstname = firstname
        self.secondname =  secondname
    def display(self):
        print(self.firstname , self.secondname)
person1=person("John","Doe")
person1.display()
class student (person):
    pass
student1=student("david","john")
student1.display()


class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def move(self):
        print("Drive!")

class Boat:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def move(self):
        print("Sail!")

class Plane:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def move(self):
        print("Fly!")

car1 = Car("Ford", "Mustang")       
boat1 = Boat("Ibiza", "Touring 20") 
plane1 = Plane("Boeing", "747")     

for x in (car1, boat1, plane1):
    x.move()   