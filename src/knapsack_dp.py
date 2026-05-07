import math


def knapsack_dp(items: list[tuple[int, int]], W: int) -> tuple[int, list[int]]:
    n = len(items)
    if n == 0:
        return 0, []

    C = sum(c for _, c in items)
    if C == 0:
        return 0, []

    INF = float("inf")

    S = [INF] * (C + 1)
    S[0] = 0

    track = [[False] * (C + 1) for _ in range(n)]

    for i in range(n):
        w_i, c_i = items[i]
        for p in range(C, c_i - 1, -1):
            new_weight = S[p - c_i] + w_i
            if new_weight < S[p]:
                S[p] = new_weight
                track[i][p] = True

    opt = 0
    for p in range(C + 1):
        if S[p] <= W:
            opt = p

    selected = []
    p = opt
    for i in range(n - 1, -1, -1):
        if track[i][p]:
            selected.append(i)
            p -= items[i][1]

    selected.reverse()
    return opt, selected


def knapsack_bruteforce(items: list[tuple[int, int]], W: int) -> tuple[int, list[int]]:
    n = len(items)
    best_value = 0
    best_subset = []

    for mask in range(1 << n):
        total_w = 0
        total_c = 0
        subset = []
        for i in range(n):
            if mask & (1 << i):
                total_w += items[i][0]
                total_c += items[i][1]
                subset.append(i)
        if total_w <= W and total_c > best_value:
            best_value = total_c
            best_subset = subset

    return best_value, best_subset
