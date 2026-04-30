import numpy as np


A = np.array([[1,2,3],[2,3,4],[-1,0,-1]],dtype=float)
B = np.array([[6],[9],[-2]],dtype=float)
AB = np.concatenate((A,B), axis=1)
[n,m] = np.shape(AB)

for i in range(0, n-1):
    pivote = AB[i,i]
    for k in range(i+1,n):
        factor = AB[k,i]/pivote
        AB[k,:] = AB[k,:]-factor*AB[i,:]

print(AB)


ultfila = n-1
ultcolumn = m-1

x = np.zeros(n, dtype=float)

for i in range(ultfila,-1,-1):
    suma = 0
    for j in range(i+1, ultcolumn, 1):
        suma += AB[i,j]*x[j]
    x[i] = (AB[i,ultcolumn] - suma)/AB[i,i]

print(x)