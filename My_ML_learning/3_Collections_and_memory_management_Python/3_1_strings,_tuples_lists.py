# А 
#  Малыши начали учить алфавит. Воспитатель попросил их назвать слова, 
# начинающиеся только с букв а, б или в.
# Напишите программу, которая проверит, что все введённые слова соответствуют этим правилам.
N = int(input())
count = 0
for i in range(N):
    word = input()
    if word[0] == 'а' or word[0] == 'б' or word[0] == 'в':
        count += 1
if count == N:
    print("YES")
else:
    print("NO")

# В
# Иногда в текстовых редакторах возникает необходимость повернуть строку — то есть 
# сделать из горизонтальной записи вертикальную.
# В Python такая функция по-умолчанию отсутствует, но это не проблема: мы напишем её сами!
word = input()
for char in word:
    print(char)

# С
# Местная редакция заказала у вас систему для отображения заголовков. 
# Чтобы лента была удобной, слишком длинные заголовки нужно сокращать и добавлять многоточие.
# Напишите программу, которая сокращает заголовки до требуемой длины.
# Если заголовок длиннее, он должен быть усечён и завершён многоточием ....
# Если заголовок помещается в заданную длину — выводите его без изменений.
L = int(input())
N = int(input())
end = "..."
while N != 0:
    heading = input()
    if len(heading) > L:
        strip__heading = heading[0:L - 3]
        new_heading = strip__heading + end
        print(new_heading)
    else:
        print(heading)
    N -= 1

# D
# В этой задаче вы поможете местному провайдеру почистить отчёты: 
# устраните системные ошибки и оставите только полезную информацию.
# Напишите программу, которая обрабатывает лог-файл, состоящий из строк, и:
# удаляет две решётки ## в начале строки, если они есть;
# удаляет всю строку, если она заканчивается на @@@.
# Ввод продолжается, пока не встретится пустая строка.
while (word := input()) != '':
    if not word.startswith("##") and not word.endswith("@@@"):
        print(word)
    elif word.endswith("@@@"):
        continue
    elif word.startswith("##"):
        print(word[2::])

# E
# Напишите программу, которая определяет, относится ли введённая строка к палиндромам.
word = input()
if list(word) == list(word[::-1]):
    print("YES")
else:
    print("NO")

# F
# Напишите программу, которая по описаниям местности определяет, сколько раз встретилась зайка.
N = int(input())
count = 0
while N != 0:
    countries = input()
    if countries.count("зайка"):
        count += countries.count("зайка")
        N -= 1
    else:
        N -= 1
print(count)

# G 
# Напишите программу, которая считывает два целых числа, введённые 
# в одной строке через пробел, и выводит их сумму.
numbers = input()
print(int(numbers[0:numbers.index(" ")]) + int(numbers[numbers.index(" ") + 1::]))

# H
# Напишите программу, которая для каждой строки описания местности:
# выводит позицию первого появления слова зайка (нумерация начинается с 1);
# если в строке нет зайки — выведите: Заек нет =(.
N = int(input())
while N != 0:
    countries = input()
    if countries.find("зайка") != -1:
        print(countries.find("зайка") + 1)
    else:
        print("Заек нет =(")
    N -= 1

# I
# В этой задаче вы сами выступите в роли интерпретатора: научитесь очищать строки кода от комментариев!
# Напишите программу, которая удаляет комментарии из кода.
# Если строка состоит только из комментария — её не нужно выводить вообще.
while (words := input()) != '':
    if words.lstrip().startswith("#"):
        pass
    else:
        print(words.split("#")[0])

# J
# В этой задаче вы реализуете простейшую версию частотного анализа:
# выясните, какая буква встречается чаще других в тексте.
# Напишите программу, которая читает строки до тех пор, 
# пока не встретится строка 'ФИНИШ', и выводит наиболее часто встречающуюся букву (в нижнем регистре).
max_count = 0
text = ''
letters = []
clean_text = ''
while (line := input()) != "ФИНИШ":
    text += line.lower()
for char in text:
    if char.isalpha():
        clean_text += char

unique_chars = []
for char in clean_text:
    if char not in unique_chars:
        unique_chars.append(char)

unique_chars.sort()

for char in unique_chars:
    count = clean_text.count(char)
    if count > max_count:
        max_count = count
        max_char = char
print(max_char)

# K
# Создайте мини-поисковик, который по ключевому слову покажет подходящие заголовки страниц.
N = int(input())
list_heads = []
while N != 0:
    head = input()
    list_heads.append(head)
    N -= 1
search_text = input().lower()
for entries in list_heads:
    if search_text in entries.lower():
        print(entries)

# L
# В детском саду ежедневно подают новую кашу на завтрак.
# Каши чередуются в следующем порядке:
# Манная;
# Гречневая;
# Пшённая;
# Овсяная;
# Рисовая.
# Ваша задача — составить расписание каш на ближайшие дни, чтобы повара знали, что готовить.
# Напишите программу, которая по числу дней N выводит, какие каши будут подаваться в ближайшие N дней.
N = int(input())
delishes = ["Манная", "Гречневая", "Пшённая", "Овсяная", "Рисовая"]
count_sum = N % 5
count_mulp = N // 5
all_delishes = delishes * count_mulp + delishes[0:count_sum]
for i in all_delishes:
    print(i)

# M
# Напишите программу, которая возводит в заданную степень все числа, что передали пользователи.
N = int(input())
numbers = []
while N != 0:
    number = int(input())
    numbers.append(number)
    N -= 1

degree = int(input())

for i in numbers:
    print(i ** degree)

# N
# Напишите программу, которая возводит в заданную степень все числа, переданные пользователем.
num = input().split()
degree = int(input())
for i in num:
    print(int(i) ** degree, end=' ')

# O
# Напишите программу, которая находит НОД всех чисел, введённых в одной строке через пробел.
num = list(map(int, input().split()))
first = num[0]
for i in num[1:]:
    a = first
    b = i
    while b:
        a, b = b, a % b
    first = a
print(first)

# P
# Напишите программу, которая по заданному количеству строк и 
# максимально допустимой длине: (по яндексу решение красное)
L = int(input())
N = int(input())

lines = []
for _ in range(N):
    lines.append(input())
total_len = sum(len(line) for line in lines)

if total_len <= L:
    for line in lines:
        print(line)
else:
    current_len = 0
    for line in lines:
        if current_len + len(line) <= L - 3:
            print(line)
            current_len += len(line)
        else:
            needed = (L - 3) - current_len
            print(line[:needed] + "...")
            break

# Q
# Теперь нужно определить, является ли строка палиндромом без учёта регистра и пробелов.
# То есть А роза упала на лапу Азора — это палиндром, а Мама мыла раму — уже нет.
# Напишите программу, которая проверяет, является ли введённая строка палиндромом.
my_list = []
text = input().lower()
for i in text:
    if i == ' ' or i == ',' or i == '.':
        continue
    else:
        my_list.append(i)

if my_list == my_list[::-1]:
    print("YES")
else:
    print("NO")