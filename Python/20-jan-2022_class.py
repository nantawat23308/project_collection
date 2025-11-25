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
    
warriors1 = Warriors(200)
print(warriors1.hit(20))
print(warriors1.hit(20)) 
print(warriors1.fountains(10))