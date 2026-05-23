def greedy_algorithm(items, budget):
    sorted_items = sorted(
        items.items(),
        key=lambda x: x[1]["calories"] / x[1]["cost"],
        reverse=True,
    )

    chosen_items = []
    total_calories = 0
    total_cost = 0

    for name, info in sorted_items:
        if budget >= info["cost"]:
            budget -= info["cost"]
            chosen_items.append(name)
            total_calories += info["calories"]
            total_cost += info["cost"]

    return {
        "items": chosen_items,
        "total_calories": total_calories,
        "total_cost": total_cost,
    }


def dynamic_programming(items, budget):
    names = list(items.keys())
    costs = [items[name]["cost"] for name in names]
    calories = [items[name]["calories"] for name in names]
    n = len(names)

    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(1, budget + 1):
            if costs[i - 1] <= w:
                dp[i][w] = max(
                    dp[i - 1][w],
                    dp[i - 1][w - costs[i - 1]] + calories[i - 1],
                )
            else:
                dp[i][w] = dp[i - 1][w]

    chosen_items = []
    w = budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            chosen_items.append(names[i - 1])
            w -= costs[i - 1]

    total_cost = sum(items[name]["cost"] for name in chosen_items)

    return {
        "items": chosen_items[::-1],
        "total_calories": dp[n][budget],
        "total_cost": total_cost,
    }


if __name__ == "__main__":
    items = {
        "pizza": {"cost": 50, "calories": 300},
        "hamburger": {"cost": 40, "calories": 250},
        "hot-dog": {"cost": 30, "calories": 200},
        "pepsi": {"cost": 10, "calories": 100},
        "cola": {"cost": 15, "calories": 220},
        "potato": {"cost": 25, "calories": 350},
    }

    test_budget = 60

    print(f"--- Результати для бюджету: {test_budget} ---")

    greedy_res = greedy_algorithm(items, test_budget)
    print("\n[Жадібний алгоритм]:")
    print(f"Обрані страви: {greedy_res['items']}")
    print(f"Загальна калорійність: {greedy_res['total_calories']} ккал")
    print(f"Витрачено бюджету: {greedy_res['total_cost']}")

    dp_res = dynamic_programming(items, test_budget)
    print("\n[Динамічне програмування]:")
    print(f"Обрані страви: {dp_res['items']}")
    print(f"Загальна калорійність: {dp_res['total_calories']} ккал")
    print(f"Витрачено budget: {dp_res['total_cost']}")