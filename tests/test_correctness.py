import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from knapsack_dp import knapsack_dp, knapsack_bruteforce
from knapsack_fptas import knapsack_fptas
from knapsack_greedy import knapsack_greedy
import generator


def test_dp_vs_bruteforce():
    print("Test: DP vs bruteforce...", end=" ")
    for seed in range(50):
        items, W = generator.random_uniform(15, max_w=50, max_c=50, seed=seed)
        dp_val, dp_sel = knapsack_dp(items, W)
        bf_val, _ = knapsack_bruteforce(items, W)
        assert dp_val == bf_val, f"seed={seed}: DP={dp_val}, BF={bf_val}"
        assert sum(items[i][0] for i in dp_sel) <= W
        assert sum(items[i][1] for i in dp_sel) == dp_val
    print("OK")


def test_fptas_approximation():
    print("Test: FPTAS approximation guarantee...", end=" ")
    for eps in [0.01, 0.05, 0.1, 0.2, 0.5]:
        for seed in range(30):
            items, W = generator.random_uniform(50, seed=seed)
            opt, _ = knapsack_dp(items, W)
            if opt == 0:
                continue
            fptas_val, fptas_sel = knapsack_fptas(items, W, eps)

            assert sum(items[i][0] for i in fptas_sel) <= W, \
                f"FPTAS вернул недопустимое решение"

            assert fptas_val >= opt / (1 + eps) - 1e-9, \
                f"eps={eps}, seed={seed}: FPTAS={fptas_val}, OPT={opt}, " \
                f"bound={opt / (1 + eps)}"
    print("OK")


def test_fptas_feasibility():
    print("Test: FPTAS feasibility...", end=" ")
    generators = [
        ("uniform", lambda s: generator.random_uniform(100, seed=s)),
        ("correlated", lambda s: generator.correlated(100, seed=s)),
        ("high_variance", lambda s: generator.high_variance(100, seed=s)),
        ("subset_sum", lambda s: generator.subset_sum_like(100, seed=s)),
    ]
    for name, gen in generators:
        for seed in range(20):
            items, W = gen(seed)
            val, sel = knapsack_fptas(items, W, 0.1)
            weight = sum(items[i][0] for i in sel)
            assert weight <= W, f"{name}, seed={seed}: weight={weight} > W={W}"
    print("OK")


def test_greedy_approximation():
    print("Test: Greedy 2-approximation...", end=" ")
    for seed in range(50):
        items, W = generator.random_uniform(100, seed=seed)
        opt, _ = knapsack_dp(items, W)
        if opt == 0:
            continue
        greedy_val, greedy_sel = knapsack_greedy(items, W)

        assert sum(items[i][0] for i in greedy_sel) <= W

        assert greedy_val >= opt / 2, \
            f"seed={seed}: greedy={greedy_val}, OPT={opt}"
    print("OK")


def test_edge_cases():
    print("Test: Edge cases...", end=" ")

    assert knapsack_dp([], 100) == (0, [])
    assert knapsack_fptas([], 100, 0.1) == (0, [])
    assert knapsack_greedy([], 100) == (0, [])

    items = [(10, 20), (5, 15)]
    val, sel = knapsack_dp(items, 0)
    assert val == 0 and sel == []

    val, sel = knapsack_fptas(items, 0, 0.1)
    assert val == 0 and sel == []

    items = [(5, 10)]
    val, sel = knapsack_dp(items, 5)
    assert val == 10 and sel == [0]

    val, sel = knapsack_dp(items, 4)
    assert val == 0 and sel == []

    items, W = generator.trivial_all_fit(10, seed=42)
    opt, sel = knapsack_dp(items, W)
    assert len(sel) == 10
    assert opt == sum(c for _, c in items)

    items, W = generator.trivial_none_fit(10, seed=42)
    val, sel = knapsack_dp(items, W)
    assert val == 0

    print("OK")


if __name__ == "__main__":
    test_edge_cases()
    test_dp_vs_bruteforce()
    test_fptas_approximation()
    test_fptas_feasibility()
    test_greedy_approximation()
    print("\nAll tests passed!")
