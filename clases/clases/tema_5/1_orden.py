import numpy as np

#para las esquinas, cogemos solo la derivada adelantada y atrasada
#resto de valores utilizan 3 puntos, x+h y x-h

x = np.array([0.0,0.1,0.2,0.3,0.4])
y = np.array([1.45,1.6,1.7,2.0,2.2])

h = x[1]-x[0]
#derivada hacia delante con metodo de lista
dxdy = np.zeros_like(x)

dxdy[0:-1] = (y[1:]-y[:-1])/h

#con bucle for
n = len(x)
d_adelantada = np.zeros(n, dtype=float)
d_atrasada = np.zeros(n,dtype = float)
d_centrada = np.zeros(n, dtype = float)

for i in range(0,n-1):
    d_adelantada[i] = (y[i+1]-y[i])/h

for i in range (1,n):
    d_atrasada[i] = (y[i]-y[i-1])/h

for i in range (1,n-1):
    d_centrada[i] = (y[i+1]-y[i-1])/(2*h)

print(dxdy)
print(d_adelantada)
print(d_atrasada)
print(d_centrada)
