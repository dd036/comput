import numpy as np

def f(x):
    return x**2-2

def df(x):
    return 2*x

def newton(x0,tol,maxiter):
    for i in range(maxiter):
        Fx = f(x0)
        dfx = df(x0)
        x1 = x0-Fx/dfx
        if abs(x1-x0)<tol:
            return x1
        x0 = x1
        print(i)
    return "no converge"

x0 = 1.e-100
tol = 1.e-10
maxiter = 1000

solucion = newton(x0,tol,maxiter)

print(solucion)