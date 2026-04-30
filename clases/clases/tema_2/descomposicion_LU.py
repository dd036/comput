import numpy as np

A = np.array([[1,2,3],[2,3,4],[-1,0,-1]],dtype=float)
B = np.array([[6],[9],[-2]],dtype=float)
#AB = np.concatenate((A,B), axis=1)


AB = A
[n,m] = np.shape(A)

L=np.identity(n,dtype=float)

for i in range(0, n-1):
    pivote = AB[i,i]
    for k in range(i+1,n):
        factor = AB[k,i]/pivote
        AB[k,:] = AB[k,:]-factor*AB[i,:]
        L[k,i] = factor
U = AB

LB=np.concatenate((L,B),axis=1)


y = np.zeros(n, dtype=float)

for i in range(0,n):
    suma = 0
    for j in range(0,m):
        suma += LB[i,j]*y[j]
    y[i] = (LB[i,m] - suma)/LB[i,i]


yt = np.transpose([y])
Uyt=np.concatenate((U,yt),axis=1)

x = np.zeros(n, dtype=float)


for i in range(n-1,-1,-1):
    suma = 0
    for j in range(i+1, m, 1):
        suma += Uyt[i,j]*x[j]
    x[i] = (Uyt[i,m] - suma)/Uyt[i,i]

print(x)

