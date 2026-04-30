import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d


#funciona con curvas suaves
#no interepola con todos los datos a la vez

x = np.array([0,1,2,3,4], dtype = float)
y = np.array([0,1,4,9,16], dtype=float)
f = interp1d(x,y,kind='quadratic')
x_new = 1.5
y_new = f(x_new)
print(y_new)

plt.plot(x,y,'o',color = 'green')
plt.plot(x_new,y_new,'o')
plt.show()