import numpy as np
import matplotlib.pyplot as plt
import sympy as sym

def lagrange(xi, pi):
    n = len(xi)
    x = sym.Symbol('x')
    polinomio = 0

    for i in range(n):
        producto = 1
        for j in range(n):
            if i!=j:
                producto  = producto*((x-xi[j])/(xi[i]-xi[j]))
        polinomio = polinomio + producto*pi[i]
    return polinomio

if __name__ == "__main__":
    x = sym.Symbol('x')
    xi = np.array([0,0.2,0.3,0.4],dtype = float)
    pi = np.array([1,1.6,1.7,2],dtype = float)

    pol_l = lagrange(xi,pi)
    pol_lex = pol_l.expand()

    #pxx se vuelve una funcion
    pxx = sym.lambdify(x, pol_lex)


    a = np.min(xi)
    b = np.max(xi)
    xin = np.linspace(a,b,100)
    pfinal = pxx(xin)

    plt.plot(xi,pi,'o')
    plt.plot(xin,pfinal)
    plt.show()
