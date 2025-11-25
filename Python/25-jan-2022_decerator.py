def d(f):
    def b(x):
        return 'Good to see '+ f(x)
    return b

@d # add decerator
def c(x):
    return x
    
    
def g(x):
    return x

print(c('Peter'))
print(g('Peter'))
import sys
print(sys.path)