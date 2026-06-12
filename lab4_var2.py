"""Вариант 11"""
def knapsack(capacity, weights, values):
    n = len(weights)
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]
    print("Заполнение таблицы динамического программирования:")
    print()
    for i in range(1, n + 1):
        for w in range(capacity + 1):
            if weights[i - 1] <= w:
                without_item = dp[i - 1][w]
                with_item = dp[i - 1][w - weights[i - 1]] + values[i - 1]
                dp[i][w] = max(without_item, with_item)
            else:
                dp[i][w] = dp[i - 1][w]
        print(f"После рассмотрения предмета {i}:")
        print(f"Вес предмета: {weights[i - 1]}, стоимость: {values[i - 1]}")
        print(dp[i])
        print()
    max_value = dp[n][capacity]
    selected_items = []
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected_items.append(i)
            w -= weights[i - 1]
    selected_items.reverse()
    return max_value, selected_items, dp
capacity = 40
weights = [2, 5, 8, 11, 14]
values = [3, 6, 9, 12, 15]
max_value, selected_items, dp = knapsack(capacity, weights, values)
total_weight = sum(weights[i - 1] for i in selected_items)
total_value = sum(values[i - 1] for i in selected_items)
print("Максимальная стоимость:", max_value)
print("Выбранные предметы:", selected_items)
print("Общий вес:", total_weight)
print("Общая стоимость:", total_value)
print()
print("Итоговый набор предметов:")
for item in selected_items:
    print(
        f"Предмет {item}: вес = {weights[item - 1]}, "
        f"стоимость = {values[item - 1]}"
    )