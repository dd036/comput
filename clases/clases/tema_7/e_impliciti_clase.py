import numpy as np
import matplotlib.pyplot as plt

def g(t,y):
    return 3000-2000*np.exp(-t)
def euler_implicito(y0,t0,tf,h):
    tiempo=[t0]
    val_y = [y0]
    t = t0
    y = y0
    while t<tf:
        t = t+h
        y = (y+h*g(t,y))/(1+1000*h)
        val_y.append(y)
        tiempo.append(t)
    return np.array(val_y), np.array(tiempo)

y0 = 0.0
t0 = 0.0
tf = 2.0
h = 0.1
val_y,tiempo =euler_implicito(y0,t0,tf,h)
y_exacta = 3-0.098*np.exp(-1000*tiempo)-2.002*np.exp(-tiempo)
error_r = np.zeros(len(val_y),dtype = float)
for i in range(len(val_y)):
    if y_exacta[i] != 0:
        error_r[i] = abs((y_exacta[i]-val_y[i])/y_exacta[i])
    else:
        error_r[i] = abs(y_exacta[i]-val_y[i])
print("---valor_y---")
print(val_y)
print("---y_exacta---")
print(y_exacta)
print("---error---")
print(error_r)
plt.plot(tiempo,val_y,'o')
plt.plot(tiempo, y_exacta)
plt.show()


