# サイコロの面の数は?: 8
# 何回振りますか?: 20
# [6, 6, 8, 5, 1, 6, 4, 4, 3, 4, 7, 5, 7, 1, 4, 2, 5, 7, 1, 7]

import random

face_number = int(input("サイコロの面の数は？"))
try_number = int(input("何回振りますか？"))

results = []

for n in range(1, try_number + 1):
    get_number = random.randint(1, face_number)
    results.append(get_number)

print(results)
