import numpy as np
from matplotlib import pyplot as plt
from scipy.integrate import solve_ivp

alpha = 0.1
g = 9.810665

t = 0
T = 12

y0 = 1e3
y_T = 0

N = 100
points = np.linspace(t, T, N)


def df_u(t, y):
    return np.array([y[1], -alpha * y[-1] - g])


def df_v(t, y):
    return np.array([y[1], -alpha * y[-1]])


sol_u = solve_ivp(df_u, [t, T], [y0, 0], t_eval=points)
sol_v = solve_ivp(df_v, [t, T], [0, 1], t_eval=points)

s = (y_T - sol_u.y[0][-1]) / sol_v.y[0][-1]
sol_v = solve_ivp(df_u, [t, T], [y0, s], t_eval=points)
plt.plot(points, sol_v.y[0])
plt.show()
