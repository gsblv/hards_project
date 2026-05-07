import math
from fractions import Fraction

from knapsack_dp import knapsack_dp


def knapsack_fptas(
    items: list[tuple[int, int]], W: int, eps: float | Fraction
) -> tuple[int, list[int]]:
    n = len(items)
    if n == 0:
        return 0, []

    eps = float(eps)
    if eps <= 0:
        raise ValueError("eps должен быть положительным")

    c_max = max(c for _, c in items)
    if c_max == 0:
        return 0, []

    K = eps * c_max / n

    scaled_items = [(w, math.floor(c / K)) for w, c in items]

    _, selected = knapsack_dp(scaled_items, W)

    original_value = sum(items[i][1] for i in selected)

    return original_value, selected
