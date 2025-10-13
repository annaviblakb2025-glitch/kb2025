from random import *
N_all = 10000000
N = 0

for _ in range(N_all):
    x = uniform(-1, 1)
    y = uniform(-1, 1)

    if x**2 + y**2 <= 1:
        N += 1

pi = 4 * N / N_all
print("Наближене значення π:", pi)
