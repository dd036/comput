import numpy as np

def granschmidt(A):
    m,n = A.shape
    Q = np.zeros((m,n),dtype = float)
    R = np.zeros((m,n),dtype = float)
    for j in range(n):
        v = A[:,j]
        for i in range(j):
            R[i,j] = np.dot(Q[:,i],A[:,j])
            v = v-R[i,j]*Q[:,i]
        R[j,j] = np.linalg.norm(v)
        Q[:,j] = v/R[j,j]
    return Q,R

# Función de eliminación de Gauss para resolver un sistema triangular superior
def gauss_elimination(R, b):
  # Creación de la matriz aumentada
  AB = np.concatenate((R, b.reshape(-1, 1)), axis=1)
  [n, m] = np.shape(AB)
  # Eliminación hacia adelante
  for i in range(0, n-1, 1):

    pivote = AB[i, i]

    adelante = i + 1

    for k in range(adelante, n, 1):

      factor = AB[k, i] / pivote

      AB[k, :] = AB[k, :] - AB[i, :] * factor

  # Sustitución hacia atrás
  X = np.zeros(n, dtype=float)

  ultfila = n - 1

  ultcolumna = m - 1

  for i in range(ultfila, -1, -1):

    suma = 0

    for j in range(i+1, ultcolumna, 1):

      suma += AB[i, j] * X[j]

    X[i] = (AB[i, ultcolumna] - suma) / AB[i, i]
  return X

# Descomposición QR de A

A = np.array([[0,1,1],
              [0,0,5],
              [1,0,1]],dtype = float)
b = np.array([4,1,5],dtype = float)

#A = np.array([[0,0,0,1],[0.2**3,0.2**2,0.2**1,1],[0.3**3,0.3**2,0.3,1],[0.4**3,0.4**2,0.4,1]],dtype=float)
#b = np.array([[1],[1.6],[1.7],[2]],dtype=float)
Q,R = granschmidt(A)
# Resolver el sistema Ax = b usando QR
print(Q)
print(R)
# Primero, calcular Q^T * b

Q_T_b = np.dot(Q.T, b)

# Luego, resolver el sistema triangular superior R * x = Q_T_b usando eliminación de Gauss

x = gauss_elimination(R, Q_T_b)

print("La solución del sistema es:")

print(x)