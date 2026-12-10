# A
# Напишите программу, которая по введённой строке выводит все её уникальные символы — без повторений.
string = input()
set_string = set(string)
for i in set_string:
    print(i, end='')

# B
# Напишите программу, которая находит общие символы в двух введённых строках.
# Символы не должны повторяться в выводе.
string_1 = set(input())
string_2 = set(input())
symbol = string_1 & string_2
print(''.join(symbol))

# C
# Мы снова наблюдаем за движением поезда — и продолжаем собирать все объекты, которые 
# попадаются в поле зрения.
# Теперь ваша задача — собрать единый список всех увиденных объектов, 
# независимо от того, в каких именно строках они встречались.
n = int(input())
result = set()
for i in range(n):
    result.update(input().split())
print(*result, sep='\n')

# D
# Напишите программу, которая определит, сколько учеников любят обе каши.
N = int(input())
M = int(input())
all_like_man = set()
all_like_ovs = set()
for i in range(N):
    surname_man = set(input().split())
    all_like_man.update(surname_man)
for j in range(M):
    surname_ovs = set(input().split())
    all_like_ovs.update(surname_ovs)
if len(all_like_man & all_like_ovs) > 0:
    print(len(all_like_man & all_like_ovs))
else:
    print("Таких нет")

# E
# После статистики по «любителям обеих каш» воспитателю захотелось знать другое: 
# сколько детей любят только одну кашу — либо манную, либо овсяную, но не обе сразу.
# Формат ввода
# В первых двух строках указывается количество детей, любящих манную и овсяную каши (N и M).
# Затем идут N+M строк — перемешанные фамилии детей.
# Гарантируется, что в группе нет однофамильцев.
N = int(input())
M = int(input())
all_kids = set()
for i in range(N + M):
    all_kids.update(input().split())
both = M + N - len(all_kids)
result = N + M - 2 * both
if result:
    print(result)
else:
    print("Таких нет")

# F
# Мы уже посчитали, сколько детей любят только одну кашу.
# Теперь давайте выясним, кто именно это делает — и выведем их по алфавиту.
N = int(input())
M = int(input())
all_kids = []
for _ in range(N + M):
    all_kids.extend(input().split())
only_one = []
for kid in all_kids:
    if all_kids.count(kid) == 1 and kid not in only_one:
        only_one.append(kid)
only_one.sort()
if only_one:
    print(*only_one, sep='\n')
else:
    print("Таких нет")

# G
# Напишите программу, которая по введённому английскому тексту кодирует каждое слово в азбуке Морзе.
morse = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..',
    'E': '.', 'F': '..-.', 'G': '--.', 'H': '....',
    'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.',
    'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
    'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..', '0': '-----', '1': '.----',
    '2': '..---', '3': '...--', '4': '....-', '5': '.....',
    '6': '-....', '7': '--...', '8': '---..', '9': '----.'
}

text = input().upper()
is_first = True

for i in text:
    if i in morse:
        if not is_first:
            print(' ', end='')
        print(morse[i], end='')
        is_first = False
    elif i == ' ':
        print()
        is_first = True

# H
# Каждый воспитанник детского сада может любить одну или несколько каш. 
# Воспитателю нужно быстро получить список фамилий тех, кто любит определённый вид каши.
# Напишите программу, которая по списку учеников и их любимых каш определяет, 
# кто именно любит заданную кашу.
N = int(input())
surname_kasha = {}
for i in range(N):
    inputed = input().split()
    surname = inputed[0]
    kasha = inputed[1:]
    surname_kasha[surname] = kasha
your_choice_of_porridge = input()
found = False
surnames = []
for surname, kasha in surname_kasha.items():
    if your_choice_of_porridge in kasha:
        surnames.append(surname)
        found = True
surnames.sort()
if not found:
    print("Таких нет")
else:
    for name in surnames:
        print(name)

# I
# Поможем детям подсчитать, сколько животных и деревьев каждого вида встречается за окном поезда.
# Напишите программу, которая по текстовому описанию местности подсчитывает, 
# сколько раз каждое слово встречается во входных данных.
counter = {}
while (countries := input()) != '':
    word = countries.split()
    for i in word:
        if i not in counter:
            counter[i] = 1
        else:
            counter[i] += 1
for description, count in counter.items():
    print(description, count)

# J
# Для международных документов русский текст преобразуется с использованием латинского алфавита.
# ГОСТ Р 52535.1-2006 задаёт правила транслитерации идентификационных карт.
# Ниже приведена таблица замен:
translit = {
    'А': 'A', 'Б': 'B', 'В': 'V', 'Г': 'G', 'Д': 'D', 'Е': 'E', 'Ё': 'E',
    'Ж': 'Zh', 'З': 'Z', 'И': 'I', 'Й': 'I', 'К': 'K', 'Л': 'L', 'М': 'M',
    'Н': 'N', 'О': 'O', 'П': 'P', 'Р': 'R', 'С': 'S', 'Т': 'T', 'У': 'U',
    'Ф': 'F', 'Х': 'Kh', 'Ц': 'Tc', 'Ч': 'Ch', 'Ш': 'Sh', 'Щ': 'Shch',
    'Ы': 'Y', 'Э': 'E', 'Ю': 'Iu', 'Я': 'Ia', 'Ъ': '', 'Ь': '',
    'а': 'a', 'б': 'b', 'в': 'v', 'г': 'g', 'д': 'd', 'е': 'e', 'ё': 'e',
    'ж': 'zh', 'з': 'z', 'и': 'i', 'й': 'i', 'к': 'k', 'л': 'l', 'м': 'm',
    'н': 'n', 'о': 'o', 'п': 'p', 'р': 'r', 'с': 's', 'т': 't', 'у': 'u',
    'ф': 'f', 'х': 'kh', 'ц': 'tc', 'ч': 'ch', 'ш': 'sh', 'щ': 'shch',
    'ы': 'y', 'э': 'e', 'ю': 'iu', 'я': 'ia', 'ъ': '', 'ь': ''
}
text = input()
resultat = ''
for char in text:
    if char in translit:
        resultat += translit[char]
    else:
        resultat += char
print(resultat)

# K
# Начальник кадровой службы хочет выяснить, сколько мужчин-однофамильцев работает в организации.
# У него есть список фамилий, и на его основании требуется определить количество сотрудников, 
# чьи фамилии совпадают хотя бы с одной другой.
# Напишите программу, которая по списку фамилий сотрудников подсчитывает общее число 
# однофамильцев — то есть людей, чья фамилия в списке встречается более одного раза.
empoyees = {}
N = int(input())
for i in range(N):
    surname = input()
    if surname not in empoyees:
        empoyees[surname] = 1
    else:
        empoyees[surname] += 1
total_duplicates = 0
for surname, count in empoyees.items():
    if count > 1:
        total_duplicates += count
print(total_duplicates)

# L
# Напишите программу, которая по списку фамилий сотрудников выводит 
# список всех однофамильцев (тех, чьи фамилии встречаются более одного раза), 
# а также количество их повторений.
empoyees = {}
N = int(input())
for i in range(N):
    surname = input()
    if surname not in empoyees:
        empoyees[surname] = 1
    else:
        empoyees[surname] += 1
duplicates = []        
for surname, count in empoyees.items():
    if count > 1:
        duplicates.append((surname, count))

duplicates.sort()
if not duplicates:
    print("Однофамильцев нет")
else:
    for surname, count in duplicates:
        print(f"{surname} - {count}")

# M
# Главный повар детского сада готовит меню на праздник и хочет выбрать блюда, 
# которые ни разу не подавались на этой неделе.
# В его распоряжении есть список блюд:
# которые можно приготовить в столовой сегодня;
# которые были приготовлены в каждый из дней недели.
# Напишите программу, которая по списку доступных сегодня блюд и 
# истории приготовления на неделе определяет, что из этого можно приготовить нового.
N = int(input())
all_delishes = set()
for _ in range(N):
    delishes_in_all = input()
    all_delishes.add(delishes_in_all)
M = int(input())
coocked_delishes = set()
for _ in range(M):
    Q = int(input())
    for _ in range(Q):
        delishes_in_a_day = input()
        coocked_delishes.add(delishes_in_a_day)
available_coocked = all_delishes - coocked_delishes
list_available_coocked = list()
for delishes in available_coocked:
    list_available_coocked.append(delishes)
list_available_coocked.sort()
if list_available_coocked:
    for j in list_available_coocked:
        print(j)
else:
    print("Готовить нечего")

# N
# Главный повар детского сада хочет быстрее определять, какие блюда можно приготовить на обед.
# У него есть список доступных продуктов и список рецептов.
# Напишите программу, которая по списку имеющихся продуктов и рецептам определяет, 
# какие блюда можно приготовить.
N = int(input())
products_available = set()
for _ in range(N):
    products = input()
    products_available.add(products)
delishes_ingredients = {}
M = int(input())
for _ in range(M):
    recipe_name = input()
    Q = int(input())
    delishes_ingredients[recipe_name] = set()
    for _ in range(Q):
        ingredients = input()
        delishes_ingredients[recipe_name].add(ingredients)
found = False
available_delishes = []        
for delishes, ingredient in delishes_ingredients.items():
    if ingredient.issubset(products_available):
        available_delishes.append(delishes)
        found = True
if available_delishes:
    for dish in sorted(available_delishes):
        print(dish)
else:
    print("Готовить нечего")