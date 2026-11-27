import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

def f_der(t, y):
    return np.array([y[1], -0.4 * y[1] - 3 * y[0]])

def method(f, t0, y0, h, N):
    t = np.linspace(t0, t0 + h * N, N + 1)
    y = np.zeros((N + 1, 2))
    y[0] = y0
    y[1] = y0 + h * f(t0, y0)
    for i in range(1, N):
        y[i + 1] = y[i] + h * (3 / 2 * f(t[i], y[i]) - 1 / 2 * f(t[i - 1], y[i - 1]))
    return t, y

t0 = 0
h = 0.1
N = 50
y0 = np.array([1, -1])
t, y = method(f_der, t0, y0, h, N)
points = np.linspace(t0, t0 + h * N, N + 1)
sol = solve_ivp(f_der, [t0, t0 + h * N], y0, t_eval=points, rtol=1e-9, atol=1e-9)
plt.plot(t, y[:, 0], label="Numerical")
plt.plot(t, sol.y[0], label="solve_ivp")
plt.legend()
plt.show()
