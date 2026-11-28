import numpy as np
import matplotlib.pyplot as plt


t = 0
T = 1

y_0 = 2
y_T = 1

N = 1001
h = (T - t) / (N - 1)
t_arr = np.linspace(t, T, N)

up = 1 / (h ** 2) - (-3 * np.log(1 + t_arr)) / (2 * h)
middle = -2 / (h ** 2) - 2 * np.sin(t_arr) ** 2
down = 1 / (h ** 2) + (-3 * np.log(1 + t_arr)) / (2 * h)

A = np.diag(up[1:-2], 1)
A += np.diag(middle[1:-1], 0)
A += np.diag(down[2:-1], -1)

B = (2 * t_arr[1:-1] - 3)
B[0] -= down[1] * y_0
B[-1] -= up[-2] * y_T

Y = np.linalg.solve(A, B)
Y = np.concatenate(([y_0], Y, [y_T]))
plt.plot(t_arr, Y)
plt.show()