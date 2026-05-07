def knapsack_greedy(items: list[tuple[int, int]], W: int) -> tuple[int, list[int]]:
    n = len(items)
    if n == 0:
        return 0, []

    order = sorted(range(n), key=lambda i: items[i][1] / items[i][0], reverse=True)

    greedy_value = 0
    greedy_selected = []
    remaining_w = W
    for i in order:
        w_i, c_i = items[i]
        if w_i <= remaining_w:
            greedy_selected.append(i)
            greedy_value += c_i
            remaining_w -= w_i

    best_single_value = 0
    best_single_idx = -1
    for i in range(n):
        w_i, c_i = items[i]
        if w_i <= W and c_i > best_single_value:
            best_single_value = c_i
            best_single_idx = i

    if greedy_value >= best_single_value:
        greedy_selected.sort()
        return greedy_value, greedy_selected
    else:
        return best_single_value, [best_single_idx]
