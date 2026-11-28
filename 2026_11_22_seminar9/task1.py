import numpy as np
from matplotlib import pyplot as plt
from scipy.integrate import solve_ivp



h = 1000
t = 0
T = 12
g = 9.8
alpha = 0.1
y_0 = h
y_T = 0
N = 100
points = np.linspace(t, T, N)


def f_der(t, y):
    return np.array([y[1], -alpha * y[1] - g])

def u_der(t, y):
    return np.array([y[1], -alpha * y[1] - g])

def v_der(t, y):
    return np.array([y[1], -alpha * y[1]])


sol_u = solve_ivp(u_der, [t, T], [y_0, 0], t_eval=points)
sol_v = solve_ivp(v_der, [t, T], [0, 1], t_eval=points)

s = (y_T - sol_u.y[0][-1]) / sol_v.y[0][-1]
sol_y = solve_ivp(f_der, [t, T], [y_0, s], t_eval=points)
plt.plot(points, sol_y.y[0])
plt.show()
