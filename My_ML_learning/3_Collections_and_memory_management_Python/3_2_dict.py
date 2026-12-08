n = int(input())
flag = False
for i in range(n):
    string = input()
    if string == 'ok' and flag == False:
        flag = True
        print(i + 1)
if not flag:
    print(0)