import numpy as np

def determinante3(matriz):
    i = 0
    r0, r1 = 1, 2
    suma = 0
    for j in range(3):
        c0, c1 = [c for c in (0,1,2) if c!=j]
        m = A[r0,c0]*A[r1,c1]-A[r0,c1]*A[r1,c0]
        suma += (1 if j%2==0 else -1)*A[i,j]*m
    return suma

A = np.array([[2,1,3],[0,-1,4],[5,2,0]], dtype=float)

print(determinante3(A))
print(np.linalg.det(A))