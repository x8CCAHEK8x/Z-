class excavator:
    def __init__(self, name, height):
        self.name = name
        self.height  = height
        if self.height > 200:
            print(f"{self.name}вы гигант")
        else:
            print(f"{self.name}У вас обычный рост")
try:
    a = input("Введите имя: ")
    b = float(input("Введите рост в см.: "))
    c = excavator(a,b)

except ValueError:
    print("Ошибка")