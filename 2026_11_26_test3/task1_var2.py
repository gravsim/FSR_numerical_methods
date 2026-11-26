import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp


def f_der(t, y):
    return - t * y + 4 * t / y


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
        y[i + 1] = (y[i] + np.sqrt(y[i] ** 2 + 16 * h * t[i + 1] * (1 + h * t[i + 1]))) / (2 * (1 + h * t[i + 1]))
    return t, y


y0 = 1
h = 0.002
length = 0.5
N = 250
t0 = 0
t1, y1 = Euler(f_der, t0, y0, h, N)
t2, y2 = Implicit_Euler(f_der, t0, y0, h, N)
sol = solve_ivp(f_der, [t0, 10], [y0], t_eval=t1, atol=1e-12, rtol=1e-12)
plt.plot(t1, y1, label="Euler")
plt.plot(t2, y2, label="Implicit_Euler")
plt.plot(t1, sol.y[0], label="solve_ivp")
plt.legend()
plt.show()
