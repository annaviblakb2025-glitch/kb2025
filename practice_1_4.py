import math
a = float(input("Введіть значення а ="))
b = float(input("Введіть значення b ="))
c = float(input("Введіть значення c ="))
D = b**2 - 4*a*c
if D > 0:
    x_1 = (-b + math.sqrt(D))/(2*a)
    x_2 = (-b - math.sqrt(D))/(2*a)
    print(f"x_1={x_1:.2f}, x_2={x_2:.2f}")
elif D == 0:
    x = -b / (2*a)
    print(f"x={x:2f}")
else:
    print("Коренів немає")

