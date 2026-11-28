import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import fsolve
from scipy.integrate import solve_ivp


def f_der(t, y):
    return t ** 2 - y


def Implicit_method(f, t0, y0, h, N):
    t = np.linspace(t0, t0 + h * N, N + 1)
    y = np.zeros((N + 1))
    y[0] = y0
    y[1] = y0 + h * f(t0, y0)
    for i in range(1, N):
        def F(x):
            return x - 4 / 3 * y[i] + 1 / 3 * y[i - 1] - 2 / 3 * h * f(t[i + 1], x)
        y[i + 1] = fsolve(F, y[i])[0]
    return t, y

t0 = 0
T = 5
y0 = 1
h = 0.1
N = 50
points = np.linspace(t0, T, N + 1)
t1, y1 = Implicit_method(f_der, t0, y0, h, N)
sol = solve_ivp(f_der, [t0, T], [y0], t_eval=points, rtol=1e-12, atol=1e-12)
plt.plot(t1, y1, label="Implicit_method")
plt.plot(t1, sol.y[0], label="solve_ivp")
plt.legend()
plt.show()
