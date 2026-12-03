
import random

score = 5

for i in range(10):
    answer = random.randint(1, 10)

    print("1〜10の数字を当ててください")
    num = int(input("数字を入力してください（終了は0）："))

    if num == 0:
        break

    if num == answer:
        print("正解です！")
        score += 10
    else:
        print("不正解です。正解は", answer, "でした。")
        score -= 1

    print("現在のスコア：", score)
    print()

print("ゲーム終了！")
print("最終スコア：", score)

