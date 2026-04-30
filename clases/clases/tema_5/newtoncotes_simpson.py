import numpy as np

fx = lambda x:np.sqrt(x)*np.sin(x)

#este metodo solo funciona con tramos pares

a = 1
b = 3
I = 0
tramos = 400
h = (b-a)/tramos

xi = a

#empezamos por el 1 por el xi-h, y va en 2 en 2 por que son 3 puntos
for i in range(1,tramos,2):
    I = I + (h/3)*(fx(xi-h) + 4*fx(xi) + fx(xi+h))
    xi = xi + h

print(I, h)