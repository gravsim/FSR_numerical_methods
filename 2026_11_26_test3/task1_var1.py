import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

a = -1.6
b = 1 / 2

def w0(t):
    return 1 + a * np.cos(b * t) ** 2

def f_der(t, y):
    return np.array([y[1], -w0(t) ** 2 * y[0]])


def Implicit_Euler(f, t0, y0, h, N):
    t = np.linspace(t0, t0 + h * N, N + 1)
    y = np.zeros((N + 1, 2))
    y[0] = y0
    for i in range(N):
        p = y[i] + h * f(t[i], y[i])
        y[i + 1] = y[i] + h * f(t[i + 1], p)
    return t, y

y0 = np.array([0, 1])
h = 1e-2
length = 10
N = int(length // h)
t0 = 0
t, y = Implicit_Euler(f_der, t0, y0, h, N)
sol = solve_ivp(f_der, [t0, 10], y0, t_eval=t, atol=1e-10)
plt.plot(t, y[:, 0], label="Numerical")
plt.plot(t, sol.y[0], label="solve_ivp")
plt.legend()
plt.show()
