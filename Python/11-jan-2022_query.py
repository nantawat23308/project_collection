import time
a = 'Read'
b = 'Write'
c = 'Close'
d = a + b + c 
file_name = time.strftime("%Y%m%d%H%M%S", time.localtime())
with open(f'/Users/nantawats/Desktop/1/{file_name}.txt', 'w+') as f:
    f.write(d)
    f.close()