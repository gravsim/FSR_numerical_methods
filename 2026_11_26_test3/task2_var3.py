import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import fsolve


def f_der(t, y):
    return np.array([1 - 3 * y[0] + (6 + 0.1 * np.sin(t)) * y[1], y[0] - 4 * y[1]])


def Euler(f, t0, y0, h, N):
    t = np.linspace(t0, t0 + h * N, N + 1)
    y = np.zeros((N + 1, 2))
    y[0] = y0
    for i in range(N):
        y[i + 1] = y[i] + h * f(t[i], y[i])
    return t, y


def Implicit_Euler(f, t0, y0, h, N):
    t = np.linspace(t0, t0 + h * N, N + 1)
    y = np.zeros((N + 1, 2))
    y[0] = y0

    for i in range(N):
        def F(x):
            return x - y[i] - h * f(t[i + 1], x)
        y[i + 1] = fsolve(F, y[i])
    return t, y

t0 = 0
T = 3
y0 = np.array([1, -2])
h_max = 4 / (7 + np.sqrt(25.4))
h = h_max / 3
N = int((T - t0) // h)
t1, y1 = Euler(f_der, t0, y0, h, N)
t2, y2 = Implicit_Euler(f_der, t0, y0, h, N)
plt.plot(y1[:, 0], y1[:, 1], label="Euler")
plt.plot(y2[:, 0], y2[:, 1], label="Implicit_Euler")
plt.legend()
plt.show()