import numpy as np
import matplotlib.pyplot as plt

def d1y(t,y):
    return y+t-t**2+1

def runge(t0,y0,h,maxiter):
    ti = t0
    yi = y0
    estimado = np.zeros((maxiter+1,2),dtype= float)
    estimado[0] = [t0,y0]

    for i in range(1,maxiter+1):
        k1 = d1y(ti, yi)
        k2 = d1y(ti+h/2,yi+(h/2)*k1)
        k3 = d1y(ti + h / 2, yi + (h / 2) * k2)
        k4 = d1y(ti + h, yi + h * k3)
        yi = yi +(h/6)*(k1+2*k2+2*k3+k4)
        ti +=h
        estimado[i]=[ti,yi]
    return estimado

t0 = 0
y0 = 1
h = 0.1
maxiter = 10
estimado = runge(t0,y0,h,maxiter)
t=estimado[:,0]
y_exacto = np.exp(t)+t+t**2
plt.plot(estimado[:,0],estimado[:,1],'o')
plt.plot(t,y_exacto)
plt.show()
