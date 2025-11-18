valueInput = int(input('Введите число: '))

# в тз написано "количество натуральных делителей" оно соответствует введеному числу до 2e9
print("Количество натуральных делителей c остатком: ", 2e9 if valueInput >= 2e9 else valueInput)

# если имелось в виду деление без остатка
naturalDivisorsCount = 0


for i in range(1, valueInput + 1):
    if valueInput % i == 0:
        naturalDivisorsCount += 1

print(f"Количество натуральных делителей без остатка: {2e9 if naturalDivisorsCount >= 2e9 else naturalDivisorsCount}")
