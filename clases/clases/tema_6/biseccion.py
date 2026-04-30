import numpy as np

def biseccion (a,b,fx,maxiter,tol):
    if fx(a)*fx(b)<0:
        for i in range(maxiter):
            c = (a + b) / 2
            error = abs(fx(c))
            if error<tol:
                print(i)
                return c
            if fx(a)*fx(c)<0:
                b=c
            else:
                a=c
    print(i)
    return c

fx = lambda x: x**3 +4*x**2 - 10

a = 1
b = 2
maxiter = 10000
tol = 1.e-10
g = biseccion(a,b,fx,maxiter,tol)
print(g)

