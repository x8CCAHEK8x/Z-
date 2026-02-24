import random

def random():
    a = [random.randint(0,10) for _ in range(10)]
    return a
def z():
    for _ in range(10):
        yield random.randint(0,10)

    print("Список случайных чисел:",random())
    gen = z()
    print("лучайные числа yield",list(gen))