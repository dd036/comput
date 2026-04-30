import numpy as np
import matplotlib.pyplot as plt

fx = lambda x:np.sqrt(x)*np.sin(x)

a = 1
b = 3
I = 0
tramos = 4
h = (b-a)/tramos

xi = a

for i in range(0,tramos):
    I = I + (h/2)*(fx(xi)+fx(xi+h))
    xi = xi + h

print(I, h)
"""
xi = np.linspace(a,b,tramos)
fi = fx(xi)
plt.plot(xi,fi)
plt.fill_between(xi,0,fi)
for i in range(0,tramos):
    plt.axvline(xi[i],color='w')

plt.plot(xi,fi)
plt.show()
"""