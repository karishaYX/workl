import math

def task1():
    n = 7
    return math.factorial(n)

def task2():
    n = 7
    rep = [2]  
    result = math.factorial(n)
    for r in rep:
        result //= math.factorial(r)
    return result

def task3():
    n = 8
    rep = [2, 2, 2]  
    result = math.factorial(n)
    for r in rep:
        result //= math.factorial(r)
    return result

def task4():
    return math.comb(12, 3) * math.comb(5, 2)

def task5():
    n = 10
    boxes = [2, 3, 3, 2]
    result = math.factorial(n)
    for b in boxes:
        result //= math.factorial(b)
    return result

def task6():
    return 5 * 4

print("1.1:", task1())
print("1.2:", task2())
print("1.3:", task3())
print("1.4:", task4())
print("1.5:", task5())
print("1.6:", task6())