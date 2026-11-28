import numpy as np
import matplotlib.pyplot as plt


def y_der(t, y):
    return np.array([y[1], y[0] ** 3 - y[0] * y[1]])

t_0 = 1
T = 2
y_0 = 1 / 2
y_T = 1 / 3
N = 100
h = (T - t_0) / N

def Euler(f, t0, y0, h, N):
    t = np.linspace(t0, t0 + h * N, N + 1)
    y = np.zeros((N + 1, 2))
    y[0] = y0
    for i in range(N):
        y[i + 1] = y[i] + h * f(t[i], y[i])
    return t, y


def F(s):
    t, y = Euler(y_der, t_0, [y_0, s], h, N)
    return y[-1, 0] - y_T


def bisection(f, a, b, eps):
    c = (a + b) / 2
    while np.abs(f(c)) > eps:
        if f(a) * f(b) > 0:
            print("ERROR")
        c = (a + b) / 2
        if f(a) * f(c) <= 0:
            b = c
        else:
            a = c
    return c

s = bisection(F, -1, 0, 1e-10)
t, y = Euler(y_der, t_0, [y_0, s], h, N)
plt.plot(t, y[:, 0], label="Numerical")
plt.plot(t, 1 / (t + 1), label="Analytical")
plt.legend()
plt.show()
