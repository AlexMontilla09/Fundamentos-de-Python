
class Person:
    species = "Humano"
    
    def __init__(self,name,age):
        self.name = name
        self.age = age
    
    @classmethod
    def change_species(cls, new_species):
        cls.species = new_species
        
    @staticmethod
    def is_older(age):
        return age >= 18
        

person1 = Person("Alex", 23)
person2 = Person("Aleman", 23)

print(person1.species)
print(person2.species)

Person.change_species("Bacano")
print(person1.species)
print(person2.species)

print(Person.is_older(16))
print(person1.is_older(person1.age))