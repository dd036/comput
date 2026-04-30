import numpy as np

def Gseidel(A, B, X, tol, maxiter):
    for i in range(n):
        for j in range(n):
            if j == i:
                D[i, j] = A[i, j]
            elif i > j:
                L[i, j] = A[i, j]
            else:
                U[i, j] = A[i, j]
    DL = D + L

    for k in range(maxiter):
        xant = X.copy()
        r = B - (U @ xant)
        AB = np.concatenate((DL, r), axis=1)

        for i in range(0, n):
            suma = 0
            # cambia n por i para actualizar con solo valores nuevos
            for j in range(0, i):
                suma += AB[i, j] * X[j]
            X[i] = (AB[i, n] - suma) / AB[i, i]

        diferencia = np.max(np.abs(X - xant))
        if diferencia < tol:
            return X
    return xant

A = np.array([[10,-1,2,0],[-1,11,-1,3],[2,-1,10,-1],[0,3,-1,8]],dtype = float)
B = np.array([[6],[25],[-11],[15]], dtype = float)



X = np.array([[0],[0],[0],[0]], dtype = float)

tol = 1.e-4
maxiter = 500

sizeA = np.shape(A)
n = sizeA[0]
D = np.zeros((n,n), dtype = float)
L = np.zeros((n, n), dtype=float)
U = np.zeros((n, n), dtype=float)

X = Gseidel(A,B,X,tol,maxiter)
print(X)