import numpy as np

A = np.array([8,7,7,8,9,9,8,7,7,6,6,6,6,6,6,6,6,6], dtype=float)

n = len(A)
suma = 0
for i in range(n):
    suma += A[i]

media = suma/n
print(suma)
print(media)
