# $ python kuku_2.py
# 行数を入力してください: 4
# 列数を入力してください: 6
# 1 2 3 4 5 6
# 2 4 6 8 10 12
# 3 6 9 12 15 18
# 4 8 12 16 20 24

row_number = int(input("行数を入力してください。＞"))
collum_number = int(input("列数を入力してください。＞"))

for r in range(1, row_number + 1):
    for c in range(1, collum_number + 1):
        print(r * c, end=" ")

    print()
