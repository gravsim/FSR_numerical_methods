import numpy as np
from matplotlib import pyplot as plt

L = 1

x_0 = 0
y_0 = 0
x_T = L
y_T = 0

alpha = 5.5
beta = 5
g = 9.81

a = 0
b = 1

N = 1001
t_arr = np.linspace(a, b, N)
h = (b - a) / (N - 1)

up = 1 / (h ** 2) + alpha / (2 * h)
middle = -2 / (h ** 2)
down = 1 / (h ** 2) - alpha / (2 * h)


A = np.diag(np.ones(N - 3), 1) * up
A += np.diag(np.ones(N - 2), 0) * middle
A += np.diag(np.ones(N - 3), -1) * down

B_y = np.ones(N - 2) * -g
B_y[0] -= down * y_0
B_y[-1] -= up * y_T
Y = np.linalg.solve(A, B_y)

B_x = beta * Y

B_x[0] -= down * x_0
B_x[-1] -= up * x_T
X = np.linalg.solve(A, B_x)

plt.plot(X, Y)
plt.show()
