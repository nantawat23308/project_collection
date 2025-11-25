class Warriors:
    def __init__(self, hp):
        self.hp = hp
        print("Initialized")
        
    def hit(self, point):
        self.hp -= point
        return self.hp
    
    def fountains(self, re):
        self.hp += re
        return self.hp
    
    def __len__(self):
        return len(self.hp)
    
class Magic(Warriors):
    def __init__(self, name, hp):
        super(Magic, self).__init__(hp)
        self.name = name

class Farmer(Warriors):
    def __init__(self, name, hp):
        Warriors.__init__(self, hp)
        self.name = name


    def far(self):
        self.hp *= 2.5
        return 'up HP to be god:',self.hp,'!!!!!!!!!!!!'
    
magic = Magic(name='god', hp=100)
print(magic.hit(2))
print(magic.fountains(300))
farmer = Farmer(name='peet', hp=300)
print(farmer.far())

print(Warriors.__dict__)
print(int.__module__)
print(int.__name__)
print(int.__bases__)
print(int.__doc__)
print(int.__class__)
print(Warriors.__getattribute__)