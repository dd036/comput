import numpy as np
import sympy as sym
from clases.tema_2.LU_SISTEMA_lib import LU_SISTEMA

def newton_s(x0,tol,maxiter):
    x = np.array(x0,dtype=float)
    for i in range(maxiter):
        f_val = np.array(F_func(x[0],x[1]),dtype = float)
        J_val = np.array(J_func(x[0],x[1]),dtype = float)
        delta = LU_SISTEMA(J_val, -f_val)
        xnew = np.zeros(len(x),dtype = float)
        #continua = True
        error = 0.0
        for j in range(len(x)):
            xnew[j] = x[j]+delta[j]

        for m in range(len(x)):
            if xnew[m]!=0:
                erk = abs((xnew[m]-x[m])/xnew[m])
            else:
                erk = abs(xnew[m]-x[m])
            if erk > error:
                error = erk
        #print(error)
        if error < tol:
            return xnew, i+1
            #if erk > tol:
                #continua = False"
        #if continua:
            #return xnew, i+1
        #print(error)
        x = xnew.copy()

    return x, maxiter

x,y = sym.symbols('x y')
var_sym = [x,y]

x0 = [0.5,0.5]
tol = 0.0001
maxiter = 100

f1 = np.exp(1)**x+y
f2 = x**2+y**2-1
func = [f1,f2]
J_sym=sym.Matrix([[sym.diff(f,var)for var in var_sym]for f in func])

F_func = sym.lambdify((x,y),func,modules='numpy')
J_func = sym.lambdify((x,y),J_sym,modules='numpy')


sol, iter = newton_s(x0,tol,maxiter)
print(sol, iter)