class Person:

    def __init__(self, person_name, person_age):
        self.name = person_name
        self.age = person_age
    def __str__(self):
        return f'{self.name} and {self.age}'

    
    def __repr__(self):
        return f'{self.name} and {self.age}'
    
    def __add__(self, other):
        return self.age + other.age

p = Person('Pankaj', 34)
d = Person('Person', 44) + Person('Person1',44)
print(d)
print(p.__str__())
print(p.__repr__())