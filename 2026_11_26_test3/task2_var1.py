import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import fsolve


def f_der(t, y):
    return -100 * (1 + 0.4 * np.exp(-t)) * y + (99 * t + 1) * np.exp(-t)

def Euler(f, t0, y0, h, N):
    t = np.linspace(t0, t0 + h * N, N + 1)
    y = np.zeros((N + 1))
    y[0] = y0
    for i in range(N):
        y[i + 1] = y[i] + h * f(t[i], y[i])
    return t, y


def Implicit_Euler(f, t0, y0, h, N):
    t = np.linspace(t0, t0 + h * N, N + 1)
    y = np.zeros((N + 1))
    y[0] = y0

    for i in range(N):
        def F(x):
            return x - y[i] - h * f(t[i + 1], x)
        y[i + 1] = fsolve(F, y[i])[0]
    return t, y

t0 = 0
T = 1
y0 = 1
h_max = 1 / 70
h = h_max / 3
N = int((T - t0) // h)
t1, y1 = Euler(f_der, t0, y0, h, N)
t2, y2 = Implicit_Euler(f_der, t0, y0, h, N)
plt.plot(t1, y1, label="Euler")
plt.plot(t2, y2, label="Implicit_Euler")
plt.legend()
plt.show()