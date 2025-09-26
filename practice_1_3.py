from unicodedata import digit

user_number = input("Введіть 4-значне число:")
summa_of_number = int(user_number[0]) + int(user_number[1]) + int(user_number[2]) + int(user_number[3])
print("Сума цифер:" , summa_of_number)