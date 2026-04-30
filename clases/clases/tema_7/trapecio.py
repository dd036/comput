import numpy as np
import matplotlib.pyplot as plt

def g(t,y):
    return y-t**2+1

def trapecio(y0,t0,tf,h):
    tiempo=[t0]
    val_y = [y0]
    t = t0
    y = y0
    while t<tf:
        t = t + h
        #independiente de la fucnion, solo hay que cambiar esta linea dependiendo de g
        y = ((1+h/2)*y+(h/2)*(2-((t-h)**2)-(t**2)))/(1-h/2)
        val_y.append(y)
        tiempo.append(t)
    return np.array(val_y), np.array(tiempo)

y0 = 0.5
t0 = 0.0
tf = 2.0
h = 0.2
val_y,tiempo =trapecio(y0,t0,tf,h)
y_exacta = (tiempo+1)**2-0.5*np.exp(tiempo)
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


