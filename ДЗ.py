# Задание 1

from math import *
n = 700
m = 750
print(ceil(m / n))


# Задание2

from math import *
a, b, c = int(input()), int(input()), int(input())
print(ceil(a / 2) + ceil(b / 2) + ceil(c / 2))


# Задание 3

i, j = int(input()), int(input())
head = j + i - 1
tail = j + i - 1
if head == tail:
    print(head)
else:
    print("Без дополнительной информации определить невозможно")


# Задание 4

a = int(input())
if (a % 4 == 0 and a % 100 != 0) or a % 400 == 0:
    print('YES')
else:
    print('NO')

# Задание 2

num = int(input())
a = num // 100
b = num // 10 % 10
c = num % 10
print(a + b + c)


# Задание 4

s = int(input())

Petya = s / 3 / 2
Seryoza = s / 3 / 2
Katya = (Petya + Seryoza) * 2
print(int(Petya), int(Katya), int(Seryoza))


# Задание 6

num = int(input())
a = num // 100000
b = num // 10000 % 10
c = num // 1000 % 10
d = num // 100 % 10
e = num // 10 % 10
f = num % 10
if a + b + c == d + e + f:
    print('YES')
else:
    print('NO')


