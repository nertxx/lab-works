'''Вариант 11'''
import math
def f(x):
    return abs(x - 2) + abs(x - 3)
def sech(a, b, eps):
    phi = (1 + math.sqrt(5)) / 2
    x1 = b - (b - a) / phi
    x2 = a + (b - a) / phi
    f1 = f(x1)
    f2 = f(x2)
    iterations = 0
    while abs(b - a) > eps:
        if f1 <= f2:
            b = x2
            x2 = x1
            f2 = f1
            x1 = b - (b - a) / phi
            f1 = f(x1)
        else:
            a = x1
            x1 = x2
            f1 = f2
            x2 = a + (b - a) / phi
            f2 = f(x2)
        iterations += 1
    x_min = (a + b) / 2
    y_min = f(x_min)
    return x_min, y_min, iterations
a = 0
b = 5
eps = 0.0001
x_min, y_min, iterations = sech(a, b, eps)
print(f"Точка минимума: x = {x_min:.4f}")
print(f"Количество итераций: {iterations}")
print(f"f({x_min:.4f}) = {y_min:.5f}")