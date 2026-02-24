def excavator(func):
    def zxc(*args,**kwargs):
        print("Функция запустилась")
        result = func(*args,**kwargs)
        print("Функция закончила работу")
        return result
    return zxc

@excavator
def z(a,b):
    return a + b
@excavator
def x(name):
    print(f"Привет,{name}!")


x("Петя")
result = z(5,8)
print(f"Результат:{result}")

