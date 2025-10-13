score =  int(input("Введіть оцінку:"))
if score > 90:
 grade = 'відмінно'
elif score > 50:
 grade = 'задовільно'
else:
 grade = 'незадовільно'
print(f'Ви набрали {score} балів, оцінка - {grade}.')
