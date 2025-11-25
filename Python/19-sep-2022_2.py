import re 

name = input("what is your name:")

match = re.search(r"^(.+), \.(.+)$",name)

if match:
    last = match.group(1)
    name = match.group(2)
    name = f"{name} {last}"
print(f"hi: {name}")



