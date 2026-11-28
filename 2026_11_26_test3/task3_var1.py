import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp


def y_der(t, y):
    return np.array([y[1], -3 * t ** 2 * y[1] + 2 * np.cos(2 * t) * y[0] + 2 * t + 3])

def u_der(t, y):
    return np.array([y[1], -3 * t ** 2 * y[1] + 2 * np.cos(2 * t) * y[0] + 2 * t + 3])

def v_der(t, y):
    return np.array([y[1], -3 * t ** 2 * y[1] + 2 * np.cos(2 * t) * y[0]])

t = 0
T = 1
y_0 = 2
y_T = 1
h = 0.01
N = 100
points = np.linspace(t, t + h * N, N + 1)

sol_u = solve_ivp(u_der, [t, T], [y_0, 0], t_eval=points)
sol_v = solve_ivp(v_der, [t, T], [0, 1], t_eval=points)

s = (y_T - sol_u.y[0][-1]) / sol_v.y[0][-1]
sol_y = solve_ivp(y_der, [t, T], [y_0, s], t_eval=points)
plt.plot(points, sol_y.y[0])
plt.show()