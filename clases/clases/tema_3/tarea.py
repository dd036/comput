import numpy as np
import matplotlib.pyplot as plt
import sympy as sym
import math as mat

#Derivada entre 3 puntos
#depende solo de las posiciones y no de los valores de y
def lagrange(xi, i):
    n = len(xi)
    x = sym.Symbol('x')

    producto = 1
    for j in range(n):
        if i!=j:
            producto  = producto*((x-xi[j])/(xi[i]-xi[j]))
    prodsimple = producto.expand()

    return prodsimple

#derivada es derivada finita, m, pendiente
def hermite(xi,pi,derivada):
    n = len(xi)
    x = sym.Symbol('x')
    Pol_Her = 0
    for i in range(0,n):
        prodsimple = lagrange(xi,i)
        deriv_pol = sym.diff(prodsimple, x)

        #sustituimos x por xi, ya que se evalua en xi
        deriv_pol_xi = deriv_pol.subs(x,xi[i])
        H = (1-2*(x-xi[i])*deriv_pol_xi)*(prodsimple**2)
        Ht = (x-xi[i])*(prodsimple**2)

        Pol_Her = Pol_Her + H*pi[i] + Ht*derivada[i]
    Pol_Her_exp = sym.expand(Pol_Her)

    return Pol_Her_exp


x = sym.Symbol('x')
xi = [(i * mat.pi) + (mat.pi / 2) for i in range(-5, 5)]

pi = [mat.sin(i) for i in xi]

derivada = np.zeros_like(xi)
#dejamos fuera los extremos
for i in range (1, len(xi)-1):
    derivada[i] = (pi[i+1]-pi[i-1])/(xi[i+1]-xi[i-1])


derivada[0] = (pi[1]-pi[0])/(xi[1]-xi[0])
derivada[-1] = (pi[-1]-pi[-2])/(xi[-1]-xi[-2])


pol_hermite = hermite(xi,pi,derivada)
pol_hermite_ex = pol_hermite.expand()

#pxx se vuelve una funcion
pxx = sym.lambdify(x, pol_hermite_ex)

a = np.min(xi)
b = np.max(xi)
xin = np.linspace(a,b,1000)
pfinal = pxx(xin)

plt.plot(xi,pi,'o')
plt.plot(xin,pfinal)
plt.show()

#poca variacion en los extremos en comparacion a lagrange