from math import *

N = int(input("Введіть кількість членів ряду N: "))

pi_my = 0
for i in range(N):
    pi_my += ((-1) ** i) / (2 * i + 1)

pi_my *= 4
error = abs(pi - pi_my)

print(f"Обчислене значення π = {pi_my}")
print(f"Похибка = {error}")

err = float(input("\nВведіть допустиму похибку err: "))

pi_my = 0
n = 0
while True:
    pi_my += ((-1) ** n) / (2 * n + 1)
    n += 1
    if abs(pi - 4 * pi_my) <= err:
        break

pi_my *= 4
print(f"\nПотрібно {n} членів ряду, щоб похибка була ≤ {err}")
print(f"Отримане значення π = {pi_my}")