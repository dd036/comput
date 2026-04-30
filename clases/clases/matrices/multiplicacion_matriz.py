import numpy as np

np.random.seed(17)
A = np.random.randint(1,10,size=(3,3))
B = np.random.randint(1,10,size=(3,3))

print(A)
print(B)
'''
#componente X componente
C = A*B
print(C)

#FILA X COLUMNA
D = A@B
print(D)

#FILA X COLUMNA con funcion numpy
E = np.matmul(A,B)
print(E)
'''

suma = A + B



def determinante(matriz):
    a1 = matriz[0,0]*matriz[1,1]*matriz[2,2]
    a2 = matriz[0,1]*matriz[1,2]*matriz[2,0]
    a3 = matriz[1,0]*matriz[2,1]*matriz[0,2]

    b1 = matriz[0,2]*matriz[1,1]*matriz[2,0]
    b2 = matriz[1,2]*matriz[2,1]*matriz[0,0]
    b3 = matriz[0,1]*matriz[1,0]*matriz[2,2]

    det = a1 + a2 + a3 - b1 - b2 - b3
    return det
print(determinante(suma))