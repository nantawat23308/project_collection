import re

d = input("enter:")
b = re.search(r'dummy'.strip(), d, flags=re.IGNORECASE)

print(b)
