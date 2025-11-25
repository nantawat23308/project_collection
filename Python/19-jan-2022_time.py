import time
t0 = time.time()
d = list(range(100))
print(time.ctime(time.time()))
print(time.gmtime(time.time()))
print(time.time()-t0)