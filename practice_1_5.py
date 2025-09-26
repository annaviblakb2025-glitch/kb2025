import math
s0 = float(input("Введіть значення s0:"))
v0 = float(input("Введіть значення v0:"))
t = float(input("Введіть значення t:"))
g = 9.8
s = s0 + v0 * t + 0.5 * g * t**2
print("s = s0 + v0 * t + 0.5 * g * t**2")
print("s =", s)

PV = float(input("Введіть значення PV:"))
INT = float(input("Введіть значення INT:"))
YRS = float(input("Введіть значення YRS:"))
FV = PV * (1 + INT / 100)**YRS
print("FV = PV * (1 + INT / 100)**YRS")
print("FV =", FV)

a = float(input("Введіть значення a:"))
p = float(input("Введіть значення p:"))
m1 = float(input("Введіть значення m1:"))
m2 = float(input("Введіть значення m2:"))
G = 4 * math.pi**2 * a**3 / (p**2 * (m1 + m2))
print("G = 4 * math.pi**2 * a**3 / (p**2 * (m1 + m2))")
print("G =", G)

aa = float(input("Введіть значення aa:"))
bb = float(input("Введіть значення bb:"))
y = float(input("Введіть значення y (у радіанах):"))
c = math.sqrt(aa**2 + bb**2 - 2 * aa * bb * math.cos(y))
print("c = math.sqrt(aa**2 + bb**2 - 2 * aa * bb * math.cos(y))")
print("c =", c)