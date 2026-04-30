import numpy as np

def LU_SISTEMA(A,B):
    if B.ndim == 1:
        B=np.transpose([B])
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

    return x

if __name__ == '__main__':
    #A = np.array([[-1.5, 2.1, 6.4], [2, 3.9, 3.1], [5, 3, 2]], dtype=float)
    #B = np.array([[-8], [7.5], [10]],dtype = float)
    A = np.array([[1, 2, -1], [1, 0, 1], [4, -4, 5]], dtype=float)
    u0 = np.array([1, 0, 0], dtype=float)
    x = LU_SISTEMA(A,u0)
    print(x)