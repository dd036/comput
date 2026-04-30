import numpy as np

#metodo con numpy

A = np.array([[1,2,3],
             [2,3,4],
             [-1,0,-1]], dtype=float)
#añadir . despues del numero para float o utilizar dtype para transformar todos valores en float

n,m = np.shape(A)

for j in range(m):
    suma = 0
    for i in range(n):
        suma +=A[j,i]
    print(suma)



#metodo codigo python
matriz = [[1,2,3],[2,3,4],[-1,0,-1]]
def suma_matriz(matriz):
    for i in matriz:
        suma = 0
        for j in i:
            suma += j
    return suma
#suma_matriz(matriz)