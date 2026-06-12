'''Вариант 11'''
import math
a=float(input("a = "))
b=float(input("b = "))
c=float(input("c = "))
d = b**2-4*a*c
if d>=0:
    sqrt_d=math.sqrt(d)
    x1=(-b+sqrt_d)/(2*a)
    x2=(-b-sqrt_d)/(2*a)
    print(f"Корни уравнения:x1={x1},x2={x2}")
    print("Проверка по теореме Виета:")
    print(f"x1+x2={x1+x2} (должно быть -b/a={-b/a})")
    print(f"x1*x2={x1*x2} (должно быть c/a={c/a})")
else:
    print("Действительных корней нет.")