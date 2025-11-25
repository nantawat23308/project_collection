data = input('ENTER:')
try:
    d,m,y = data.split(' ')
except ImportError:
    d,m,y = data.split(' ')
d,m,y = int(d),int(m),int(y)
y = y-543
n =31
mo = [4,6,7,11]
if m in mo:
    n = 30
else:
    if m == 2:
        n =28
        if y%400 ==0:
            n = 29
        else:
            if y%4==0 and y%100!=0:
               n = 29
d = d + 15
if d>n:
    d = d - n
    m = m + 1
else:
    if m>12:
        m = m - 12
        y = y + 1
    else:
        y = y + 543
print('{}/{}/{}'.format(d,m,y)) 
 
 
    