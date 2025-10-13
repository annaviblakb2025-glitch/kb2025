ukr_upp_char = "АБВГҐДЕЄЖЗИІЇЙКЛМНОПРСТУФХЦЧШЩЬЮЯабвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
k = int(input("Введіть ключ, k:"))
n = 66
letter =input("Введіть букву:")
rel = input("Виберіть режим (зашифрування/розшифрування):")

result = ""

if rel == "зашифрування" or rel == "Зашифрування":
    for i in letter:
        position = ukr_upp_char.find(i)
        y = (position + k) % n
        z = ukr_upp_char[y]
        print(z)
elif rel == "розшифрування" or rel == "Розшифрування":
    for i in letter:
        position = ukr_upp_char.find(i)
        x = (position - k)% n
        p = ukr_upp_char[x]
        print(p)

