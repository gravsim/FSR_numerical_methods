import numpy as np
from matplotlib import pyplot as plt

init0 = np.array([0.0, 0.0])
init1 = np.array([1.0, 0.0])

alpha = 5.5
beta = 5
g = 9.81

a = 0
b = 1

N = 1001
t_arr = np.linspace(a, b, N)
h = (b - a) / (N - 1)

A = np.diag(np.ones(N - 3) * (1 / (h ** 2) + alpha / (2 * h)), 1)
A += np.diag(np.ones(N - 2) * (-2 / (h ** 2)), 0)
A += np.diag(np.ones(N - 3) * (1 / (h ** 2) - alpha / (2 * h)), -1)

B = np.ones(N - 2) * -g
Y = np.linalg.solve(A, B)
B1 = beta * Y
B1[-1] = B[-1] - (1 / (h ** 2) + alpha / (2 * h))
X = np.linalg.solve(A, B1)

plt.plot(X, Y)
plt.show()