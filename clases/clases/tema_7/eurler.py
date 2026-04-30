import numpy as np
import matplotlib.pyplot as plt

def f(y):
    return -2*y

#en este caso necesitamos t final en vez de maxiter
def euler(f, y0,t0,tf,h):
    t = t0
    y = y0
    timepos = [t0]
    val_y = [y0]
    while t<tf:
        y = y + h*f(y)
        t = t+h
        timepos.append(t)
        val_y.append(y)

    return np.array(timepos), np.array(val_y)


y0 = 1.0
t0 = 0.0
tf = 2.0
h = 0.1

tiempo, valor_y = euler(f,y0,t0,tf,h)
y_exacta = np.exp(-2*tiempo)
error_r = np.zeros(len(valor_y),dtype = float)
for i in range(len(valor_y)):
    if y_exacta[i] != 0:
        error_r[i] = abs((y_exacta[i]-valor_y[i])/y_exacta[i])
    else:
        error_r[i] = abs(y_exacta[i]-valor_y[i])
print("---valor_y---")
print(valor_y)
print("---y_exacta---")
print(y_exacta)
print("---error---")
print(error_r)
"""plt.plot(tiempo,valor_y)
plt.plot(tiempo, y_exacta,'o')
plt.show()"""


