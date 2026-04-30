import numpy as np
import matplotlib.pyplot as plt
import sympy as sym
from mpl_toolkits import mplot3d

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

#fig = plt.figure()
#ax = plt.axes(projection='3d')

x = sym.Symbol('x')
t = np.array([0, 0.15, 0.3, 0.45, 0.6, 0.75, 0.9, 1.05, 1.2],dtype = float)
xt = np.array([0,0.5,1,1.5,1.8,2,1.9,1.1,0.3],dtype = float)
yt = np.array([0,4.44,8.88,13.31,17.75,22.19,26.63,31.06,35.5], dtype = float)
zt = np.array([0,0.81,1.4,1.77,1.91,1.84,1.55,1.03,0.3], dtype = float)



polx = lagrange(t,xt)
polx_lex = polx.expand()
pxx = sym.lambdify(x, polx_lex)
a = np.min(t)
b = np.max(t)
xin = np.linspace(a,b,100)
pxfinal = pxx(xin)
plt.plot(t,xt,'o')
plt.plot(xin,pxfinal)
plt.show()

poly = lagrange(t,yt)
poly_lex = poly.expand()
pxy = sym.lambdify(x,poly_lex)
pyfinal = pxy(xin)
plt.plot(t,yt,'o')
plt.plot(xin,pyfinal)
plt.show()

polz = lagrange(t,zt)
polz_lex = polz.expand()
pxz = sym.lambdify(x,polz_lex)
pzfinal = pxz(xin)
plt.plot(t,zt,'o')
plt.plot(xin,pzfinal)
plt.show()

#3d plot
ax=plt.axes(projection='3d')
ax.plot3D(xt,yt,zt,'o')
ax.plot3D(pxfinal,pyfinal,pzfinal)
plt.show()
