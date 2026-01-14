# データを入力してください(スペース区切り) > 1 1 2 3 5 8 13 21
# 合計値: 54
# 最大値: 21
# 最小値: 1
# 平均値: 6


def main():
    # データの入力を受け取る
    input_str = input("データを入力してください（スペース区切り）＞")
    # 受け取ったデータをスペースで分割してリストを作成
    numbers = [int(x) for x in input_str.split()]

    def calculate_sum(numbers):
        total = 0
        for n in numbers:
            total += n
        return total

    def calculate_max(numbers):
        current_max = numbers[0]
        for n in numbers:
            if n > current_max:
                current_max = n

        return current_max

    def calculate_min(numbers):
        current_min = numbers[0]
        for n in numbers:
            if n < current_min:
                current_min = n

        return current_min

    def calculate_ave(numbers):
        average = sum(numbers) // len(numbers)

        return average

    print(f"合計値: {calculate_sum(numbers)}")
    print(f"最大値: {calculate_max(numbers)}")
    print(f"最小値: {calculate_min(numbers)}")
    print(f"平均値: {calculate_ave(numbers)}")


if __name__ == "__main__":
    main()
