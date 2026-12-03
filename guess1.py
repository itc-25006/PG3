
import random

answer = random.randint(1, 20)

for i in range(1, 7):
    num = int(input("1〜20の数字を入力してください："))

    if num < answer:
        print("あなたの推定値は小さいです")
    elif num > answer:
        print("あなたの推定値は大きいです")
    else:
        break

if num == answer:
    print("当たり！", i, "回で当てました！")
else:
    print("残念！正解は", answer, "でした")

