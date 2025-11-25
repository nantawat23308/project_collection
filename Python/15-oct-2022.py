import sys
class Student:
    def __init__(self, name, house, patronus):
        if not name:
            raise ValueError("missing name")
        if house not in ["Gryffindor", "Hyfflepuff", "Ravenclaw", "Slytherin"]:
            raise ValueError("Invalid house")
        self.name = name
        self.house = house
        self.patronus = patronus
        
    def __str__(self):
        return f"{self.name} from {self.house}"
    
    def charm(self):
        match self.patronus:
            case "Stag":
                return "😊"
            case "Otter":
                return "🦦"
            case "Jack Russel":
                return "🐕"
            case _:
                return "🦬"
def main():
    student = get_student()
    print("Expectro Patronum!")
    print(student.charm())

def get_student():
    name = input("Name: ")
    house = input("House: ")
    pratonus = input("Pratonus: ")
    student = Student(name, house, pratonus)
    return student

if __name__ == "__main__":
    main()