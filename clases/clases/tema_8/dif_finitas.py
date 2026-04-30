import numpy as np
import matplotlib.pyplot as plt
from clases.tema_2.LU_SISTEMA_lib import LU_SISTEMA

a = 0
b = 1
n = 100
h = (b-a)/n
x = np.zeros(n-1, dtype = float)
B = np.zeros(n-1, dtype = float)
A = np.zeros((n-1,n-1), dtype=float)

for i in range(1, n):
    x[i-1]=a+i*h

for j in range(n-1):
    B[j] = -(h**2)*(np.pi**2)*(np.sin(np.pi*x[j]))

for k in range(n-1):
    A[k,k] = -2.0
    #if para generar valores de las esquinas, las if son independientes
    if k>0:
        A[k,k-1]= 1.0
    if k<n-2:
        A[k,k+1] = 1.0

y = LU_SISTEMA(A.copy(),B)

#añadimos puntos iniciales para la grafica
x_total = np.zeros(n+1,dtype = float)
y_total = np.zeros(n+1, dtype = float)
x_total[0] = a
x_total[-1] = b
y_total[0] = 0.0
y_total[-1] = 0.0
for i in range(1,n):
    x_total[i] = x[i-1]
    y_total[i] = y[i-1]

y_exacta=np.zeros(n+1,dtype = float)
for i in range(n+1):
    y_exacta[i] = np.sin(np.pi*x_total[i])

plt.plot(x_total,y_total,'o')
plt.plot(x_total,y_exacta)
plt.show()