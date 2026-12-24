# Лабораторная работа #2

print("Задание 1")
N, sum_odd = int(input("Введите число-границу суммированиие нечетных чисел от 1 до N: ")), 0
for i in range(1, N + 1, 2):
    sum_odd += i
print("Готово. Сумма: ", sum_odd)

print("Задание 2")


def ask_two_numbers():
    sn1 = input("Введите два числа для нахождения НОД: ")
    if " " in sn1:
        try:
            sn1, sn2 = sn1.split(" ")
            n1, n2 = int(sn1), int(sn2)
        except:
            print("Некорректный ввод. Попробуйте позже.")
            return
    else:
        try:
            n1 = int(sn1)
            n2 = int(input())
        except:
            print("Некорректный ввод. Попробуйте позже.")
            return
    return n1, n2


a, b = ask_two_numbers()
for i in range(min(a, b), 0, -1):
    if not a % i and not b % i:
        break
print("НОД:", i)

print("Задание 3")
text = input("Введите текст для посчёта гласных: ")
vowels = "аеёиоуыэюя"
count = 0
for char in text.lower():
    if char in vowels:
        count += 1
print("Гласных в строке:", count)

print("Задание 4")


def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)


c, d = ask_two_numbers()
print("НОД через алгоритм Евклида:", gcd(c, d))

print("Задание 5")
N = int(input("Введите длину ряда чисел Фибоначчи: "))
fib = [0, 1]
for i in range(2, N):
    fib.append(fib[-1] + fib[-2])
print("Первые", N, "чисел Фибоначчи: ", fib)