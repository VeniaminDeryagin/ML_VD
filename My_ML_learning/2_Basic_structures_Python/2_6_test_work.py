# 2.1
# Недавно началась образовательная программа. Вас попросили подготовить аналитику по прошедшим активностям и 
# сделать вывод «усваивается ли учебный материал?».
# Что нужно сделать
# Первым делом, чтобы переходить к анализу и расчётам, необходимо считать критичные входные данные. 
# Ваша задача — вывести их последовательно, в заданном виде.
# Формат ввода
# Одна строчка, в которой через пробел подаются следующие данные:
# N M Q cw sw hw tw
# N (num_students) — число учеников на курсе
# M (num_lessons) — количество занятий в курсе
# Q (max_rating) — максимальный рейтинг
# cw (classwork_coefficient) — коэффициент для активности на занятии
# sw (selfwork_coefficient) — коэффициент для практики
# hw (homework_coefficient) — коэффициент для домашней работы
# tw (testwork_coefficient) — коэффициент для контрольной работы

string = input()
N, M, Q, cw, sw, hw, tw = map(int, string.split())
total_sum = 0
surname = input()
if M < 1 or cw <= 0 or sw <= 0 or hw <= 0 or tw <= 0:
    print("Во введённых данных ошибка")
else:
    while M != 0:
        a, b, c, d = map(int, input().split())
        M -= 1
        total_sum = total_sum + (a * cw + b * sw + c * hw + d * tw)
    total = total_sum / Q * 100
    if total_sum  > Q:
        print("Во введённых данных ошибка")
    else:
        print(f"{surname}{round(int(total))}%")

# 2.2
# Ваша задача — проанализировать вовлечённость ученика и вычислить его рейтинг. А если входные данные окажутся неверными — указать это.
string = input()
N, M, Q, cw, sw, hw, tw = map(int, string.split())
total_sum = 0
surname = input()
if M < 1 or cw <= 0 or sw <= 0 or hw <= 0 or tw <= 0:
    print("Во введённых данных ошибка")
else:
    while M != 0:
        a, b, c, d = map(int, input().split(","))
        M -= 1
        total_sum = total_sum + (a * cw + b * sw + c * hw + d * tw)
    total = total_sum / Q * 100
    if total > Q:
        print("Во введённых данных ошибка")
    else:
        print(f"{surname} {round(total)}%")

# Что нужно сделать
# Вывести общие показатели учеников программы: максимальное, среднее и минимальное значение 
# рейтинга в процентах от максимально возможного.
# Округлить результаты до целого значения с помощью функции round().
# Вывести лучших учеников: топ-3 лидера по рейтингу, их фамилии в порядке убывания 
# рейтинга и заработанный процент от максимального количества баллов. Если у 
# студентов равный рейтинг (в абсолютном значении), то они идут в порядке их ввода — 
# кто первый указан, тот выше по рейтингу и находится. Фамилии учеников уникальны.
# На основе данных сделать предварительный вывод, насколько усваивается курс:
# Если среднее значение рейтинга <= 50 — курс усваивается плохо.
# Если среднее значение рейтинга > 50 — курс усваивается хорошо.
# Также нужно проверить правильность введённых данных и расчётов. 
# Если есть ошибки, выводим строку «Во введённых данных ошибка»

string = input()
grade_max = 0
grade_min = 0
grade_avg = 0
list_grade_surname = []
list_grade = []
courses_win = True
N, M, Q, cw, sw, hw, tw = map(int, string.split())
max_possible = M * 5 * (cw + sw + hw + tw)
if M < 1 or N < 3 or cw <= 0 or sw <= 0 or hw <= 0 or tw <= 0 or max_possible > Q:
    print("Во введённых данных ошибка")
    quit()
else:
    while N != 0:
        surname_student = input()
        N -= 1
        total_sum_for_lessons = 0
        origin_M = M
        while origin_M != 0:
            a, b, c, d = map(int, input().split(","))
            origin_M -= 1
            total_sum_for_lessons = total_sum_for_lessons + (a * cw + b * sw + c * hw + d * tw)
        total_sum_for_one_student = total_sum_for_lessons / Q * 100
        list_grade_surname.append((total_sum_for_one_student, surname_student))
        list_grade.append(total_sum_for_one_student)
grade_max = round(max(list_grade))
grade_min = round(min(list_grade))
grade_avg = round((sum(list_grade) / len(list_grade)))
if grade_avg <= 50:
    courses_win = False
list_grade_surname.sort(key=lambda x: x[0], reverse=True)
print(int(grade_max), int(grade_avg), int(grade_min))
for i in range(3):
    percent = round(list_grade_surname[i][0])
    surname = list_grade_surname[i][1]
    print(f"{surname} {percent}%")
if courses_win:
    print("Курс усваивается хорошо")
else:
    print("Курс усваивается плохо")