# A
# Научимся писать функцию, которая выводит приветствие в нужном формате.
# Напишите функцию print_hello(name), которая принимает имя и выводит строку приветствия:
# Hello, <имя>!

def print_hello(name):
    print(f"Hello, {name}!")

# B
# Напишите функцию gcd, которая принимает два натуральных числа и возвращает их наибольший общий делитель.
def gcd(number_1: int, number_2: int):
    while number_2:
        number_1, number_2 = number_2, number_1 % number_2
    return number_1

# C
# Разработайте функцию number_length, которая принимает одно целое число и возвращает его длину без учёта знака.
def number_length(number: int):
    if number < 0:
        return (len(str(number)) - 1)
    else:
        return (len(str(number)))

# D
# Напишите функцию take_small(money), которая принимает список номиналов и возвращает новый список —
# только с теми значениями, которые меньше 100.
# Порядок элементов должен сохраниться.
def take_small(money: list):
    result = []
    for i in money:
        if i < 100:
            result.append(i)
    return result

# E
# Создайте две функции:

# click() — увеличивает значение счётчика на 1;
# get_count() — возвращает текущее значение счётчика.
count = 0


def click():
    global count
    count += 1


def get_count():
    return count

# F
# Петя и Ваня решили сыграть в игру «Перетягивание числа».
# Правила простые:

# Петя увеличивает общее число.
# Ваня уменьшает его.
# Если в итоге получается положительное число — побеждает Петя.
# Если отрицательное — выигрывает Ваня.
# Если сумма равна нулю — ничья.
# Создайте две функции:

# move(player, number) — принимает имя игрока и его число, обновляет общий счёт;
# game_over() — возвращает результат: 'Петя', 'Ваня' или 'Ничья'.
# Общая сумма изначально равна 0.
all_number = 0


def move(player: str, number: int):
    global all_number
    if player == "Петя":
        all_number += number
    elif player == "Ваня":
        all_number -= number


def game_over():
    if all_number > 0:
        return "Петя"
    elif all_number < 0:
        return "Ваня"
    else:
        return "Ничья"

# G
# Напишите функцию max2D(matrix), которая принимает список списков целых чисел и возвращает максимальный элемент.
def max2D(matrix):
    return max(max(row) for row in matrix)