import re


data = re.search(r'SAL.+', input('Enter:'),flags=re.IGNORECASE)
print(data)

f = lambda x: x**2
print(f(2))

d = [1,1,23,23,123]
print(*(list(map(f,d))))