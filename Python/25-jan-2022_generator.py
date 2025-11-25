def inte():
    yield 'i'
    yield 'j'
    yield 'k'
    
    
for i in inte():
    print(i)
try:
    print('x')
except Exception as e:
    print('Error:',e)
    print('Fuck')

print([i**4 for i in range(8)])
    