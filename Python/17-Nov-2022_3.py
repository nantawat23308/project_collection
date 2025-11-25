text = 'T3BXXXXXXX'


test = text[:2]
rep = text[3:-1]

for x in range(10):
    y = 0000000+x
    z = str(y)
    temp = text.replace(rep,z)
    print(temp)