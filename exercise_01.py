zeroCount = 0

for value in range(1,int(input("Введите количество значений: ")) + 1):
    if int(input(f"Число № {value}: ")) == 0:
        zeroCount += 1

print(f"Вы ввели {zeroCount} равных нулю")
