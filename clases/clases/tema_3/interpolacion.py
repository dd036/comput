import numpy as np
import matplotlib.pyplot as plt

A = np.array([[0.2**3,0.2**2,0.2**1,1],[0.3**3,0.3**2,0.3,1],[0.4**3,0.4**2,0.4,1],[0,0,0,1]],dtype=float)
B = np.array([[1.6],[1.7],[2],[1]],dtype=float)
AB = np.concatenate((A,B), axis=1)
[n,m] = np.shape(AB)

for i in range(0, n-1):
    pivote = AB[i,i]
    for k in range(i+1,n):
        factor = AB[k,i]/pivote
        AB[k,:] = AB[k,:]-factor*AB[i,:]

ultfila = n-1
ultcolumn = m-1

x = np.zeros(n, dtype=float)

for i in range(ultfila,-1,-1):
    suma = 0
    for j in range(i+1, ultcolumn, 1):
        suma += AB[i,j]*x[j]
    x[i] = (AB[i,ultcolumn] - suma)/AB[i,i]

xi = np.array([[0],[0.2],[0.3],[0.4]],dtype = float)
pi = np.array([[1],[1.6],[1.7],[2]],dtype = float)
plt.plot(xi,pi,'o')
a = np.min(xi)
b = np.max(xi)
pxi = np.linspace(a,b,100)

xx = pxi
px = x[0]*xx**3+x[1]*xx**2+x[2]*xx+x[3]

plt.plot(xx,px)
plt.show()
