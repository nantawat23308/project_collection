students = [
    {"name": "John", "house": "gr"},
    {"name": "Arther", "house": "gr"},
    {"name": "lindar", "house": "gr"},
    {"name": "Watson", "house": "sl"},
]


"""grs = [
    student["name"] for student in students if student["house"] == "gr"
]

for gr in sorted(grs):
    print(gr)"""
    
def isgr(s):
    return s["house"] == "gr"

gryf = filter(isgr, students)   #return True of False
for grf in sorted(gryf, key=lambda s: s["name"]):
    print (grf["name"])
    
