import numpy as np
import matplotlib.pyplot as plt

#solo hay que modificaar sistema dependiendo de la ecuacion inicial
#esto es el sistema de ecuaciones
def sistema(t,Y):
    y1 = Y[0]
    y2 = Y[1]
    return np.array([y2,-y1], dtype = float)

def rk4(t0,y0,h,maxiter):
    T = np.zeros((maxiter+1), dtype = float)
    #tenemos y1 e y2, por lo que necesitamos 2 puntos
    Y = np.zeros((maxiter+1,2), dtype = float)
    T[0] = t0
    Y[0] = y0
    t = T[0].copy()
    y = Y[0].copy()
    for i in range(1,maxiter+1):
        k1 = sistema(t, y)
        k2 = sistema(t+h/2,y+(h/2)*k1)
        k3 = sistema(t + h / 2, y + (h / 2) * k2)
        k4 = sistema(t + h, y + h * k3)
        y = y +(h/6)*(k1+2*k2+2*k3+k4)
        t += h
        T[i] = t
        Y[i] = y
    return T,Y

def phi(s,h,maxiter):
    Y0 = np.array([0.0,s], dtype = float)
    T, Y = rk4(0.0,Y0,h,maxiter)
    #se puede utilizar Y[maxiter] o Y[-1]
    return Y[-1,0]-1.0

a = 0.0
b = np.pi / 2
h = 0.1

maxiter = int((b-a)/h)

s1 = 0.5
s2 = 1.5
tol = 1.e-5
s = 0
n = 20

for k in range(n):
    phi1 = phi(s1,h,maxiter)
    phi2 = phi(s2,h,maxiter)
    s_new = s2-((phi2*(s2-s1))/(phi2-phi1))

    error = abs(s_new-s2)
    if error<tol:
        s2 = s_new
        break
    s1 = s2
    s2 = s_new


Y0 = np.array([0.0,s2], dtype = float)
T, Y = rk4(0.0,Y0,h,maxiter)

t_exacta = np.linspace(a,b,200)
y_exacta = np.sin(t_exacta)

plt.plot(T,Y[:,0],'o')
plt.plot(t_exacta,y_exacta)
plt.show()