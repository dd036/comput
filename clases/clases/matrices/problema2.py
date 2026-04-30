import matplotlib.pyplot as plt
import numpy as np

a = 10.0
v = 5.0
t0 = 10.0
tf = 50.0
n = 200
t = np.linspace(t0,tf,n)

x = v*t + 0.5*a*t**2

plt.plot(t,x, 'o')
plt.show()

