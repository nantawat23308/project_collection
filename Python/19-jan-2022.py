d = 0
import time

tim_now = 'Time ref:'+ str(time.time())
with open('retest.txt', 'w+') as f:
    f.write(tim_now) #- 60*60*24*30*12, 'seconds')
    data = f.read()
    print(data)