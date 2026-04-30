import numpy as np

def jacobi(A,B,X,tol,maxiter):
    n = len(X)
    X_nuevo = X.copy()
    error = X.copy()

    for t in range(maxiter):
        for i in range(n):
            suma = 0
            suma_err = 0
            for j in range(n):
                if j!=i:
                    suma += A[i,j]*X[j]
            X_nuevo[i] = (B[i]-suma)/A[i,i]
            error[i] = (X_nuevo[i]-X[i])**2
            suma_err = suma_err + error[i]
        if np.sqrt(suma_err)<tol:
            return X_nuevo
        X=X_nuevo.copy()
    return X


A = np.array([[10,-1,2,0],[-1,11,-1,3],[2,-1,10,-1],[0,3,-1,8]],dtype = float)
B = np.array([[6],[25],[-11],[15]], dtype = float)

X = np.array([[0],[0],[0],[0]], dtype = float)

tol = 1.e-4
maxiter = 1000

X = jacobi(A,B,X,tol,maxiter)

print(X)