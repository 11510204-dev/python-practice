for i in range(1, 10):
    for j in range(1, i+1):
        print("{0}*{1}={2:<2}".format(j, i, i*j), end=" ")
    print()

print('P#01 is over!\n\n')


數字 = int(input("請輸入一個整數："))

if 數字 <= 1:
    print(數字, "不是質數")
else:
    是質數 = True
    for i in range(2, int(數字**0.5) + 1):
        if 數字 % i == 0:
            是質數 = False
            break
    if 是質數:
        print(數字, "是質數")
    else:
        print(數字, "不是質數")

print('P#02 is over!\n\n')


數字1 = int(input("請輸入第一個整數："))
數字2 = int(input("請輸入第二個整數："))

a = abs(數字1)
b = abs(數字2)

while b != 0:
    a, b = b, a % b

print(數字1, "和", 數字2, "的最大公因數為：", a)
print('P#03 is over!\n\n')


數字1 = int(input("請輸入第一個整數："))
數字2 = int(input("請輸入第二個整數："))

a = abs(數字1)
b = abs(數字2)

c, d = a, b
while d != 0:
    c, d = d, c % d
最大公因數 = c

最小公倍數 = (a * b) // 最大公因數

print(數字1, "和", 數字2, "的最小公倍數為：", 最小公倍數)

print('P#04 is over!\n\n')


總和 = 0

for 數字 in range(1, 101):
    if 數字 % 5 == 0:
        總和 += 數字

print("1~100 的 5 的倍數總和為：", 總和)

print('P#05 is over!\n\n')


總和 = 0

for 分子 in range(1, 98, 2):
    分母 = 分子 + 2
    總和 += 分子 / 分母

print("序列的總和為：", 總和)

print('P#06 is over!\n\n')


n = 60000

sum_left = 0.0
for i in range(1, n+1):
    sum_left += 1 / i

sum_right = 0.0
for i in range(n, 0, -1):
    sum_right += 1 / i

print("由左到右加總的結果：", sum_left)
print("由右到左加總的結果：", sum_right)

print('P#07 is over!\n\n')


起始值 = int(input("請輸入起始值："))
終止值 = int(input("請輸入終止值："))

for 數字 in range(起始值, 終止值 + 1):
    print(數字)

print('P#08 is over!\n\n')


def 列印星星(數量):
    print('*' * 數量)

for i in range(1, 11):
    列印星星(i)

print('P#09 is over!\n\n')


行數 = 8
for i in range(1, 行數 + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

行數 = 8
for i in range(行數, 0, -1):
    for j in range(i):
        print('*', end="")
    print()
print('P#010 is over!\n\n')