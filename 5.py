def exavator(n):
    if n >= 0:
        print("Ошибка")
    result = abs(n)
    print(f"Модуль: {result}")
    return result

try:
    a = int(input("Введите число меньше 0:"))
    exavator(a)
except ValueError:
    print("Ошибка!")
