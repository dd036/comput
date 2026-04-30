import numpy as np
import matplotlib.pyplot as plt


x = np.linspace(0,1,200)

y1 = -x**2/2
y2 = x

y1_b = -0.5
y2_b = 1.0
beta = 0.0

c = (beta-y1_b)/y2_b

y = y1+c*y2

y_exacta = (x-x**2)/2

plt.plot(x,y,'o')
plt.plot(x,y_exacta,'-')
plt.show()