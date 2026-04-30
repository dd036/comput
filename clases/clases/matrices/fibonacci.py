import numpy as np
import matplotlib.pyplot as plt


n = 100

F=np.zeros(n+1, dtype=float)

F[0] = 0.0
F[1] = 1.0

ratio  = []
idx = []

for a in range(1, n):
    F[a+1] = F[a]+F[a-1]
    ratio.append(F[a+1]/F[a])
    idx.append(a)

plt.plot(idx, ratio, 'o')
plt.show()