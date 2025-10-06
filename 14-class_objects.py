
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def work(self):
        return f"{self.name} de {self.age} esta trabajando duro." 

person1 = Person("Alex", 23)
person2 = Person("wil", 23)

print(person1.work())
print(person2.work())