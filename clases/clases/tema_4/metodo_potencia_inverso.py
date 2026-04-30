import numpy as np
from tema_2.LU_SISTEMA_lib import LU_SISTEMA

#A tiene que ser invertible
#esta funcino te devuelve el menor lambda

def pot_inversa(A,u0,tol,maxiter):
    u = np.array(u0,dtype = float)
    u = u/np.linalg.norm(u)
    lambda_old = 0.0

    for k in range(maxiter):
        #u se actualiza, por eso lo utilizamos u en vez de u0
        y=LU_SISTEMA(A,u)
        u = y/np.linalg.norm(y)
        lambda_new = u@(A@u)
        residuo = np.linalg.norm(A@u-lambda_new*u)
        if abs(lambda_new-lambda_old)<tol:
            return lambda_new, u, residuo, k+1
        lambda_old=lambda_new
        #print(lambda_new,u,residuo,k+1)
    return lambda_new, u, residuo, k+1


#A = np.array([[1,2,-1],[1,0,1],[4,-4,5]],dtype=float)
#u0 = np.array([1,0,0],dtype = float)

#A= np.array([[2,-1],[-1,2]],dtype=float)
#u0= np.array([1,1],dtype=float)

#A= np.array([[1,0],[1,3]],dtype=float)
#u0= np.array([1,0],dtype=float)

#A= np.array([[-1,0],[-1,-3]],dtype=float)
#u0= np.array([1,0],dtype=float)

A= np.array([[2,1],[1,2]],dtype=float)
u0= np.array([1,1],dtype=float)

tol = 1.e-10
maxiter = 1000

lambda_new, u, residuo, k = pot_inversa(A,u0,tol,maxiter)
print(lambda_new, u, residuo, k)