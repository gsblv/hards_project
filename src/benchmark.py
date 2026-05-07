import time
import csv
import sys
import os

from knapsack_dp import knapsack_dp
from knapsack_fptas import knapsack_fptas
from knapsack_greedy import knapsack_greedy
import generator


def measure(func, *args) -> tuple:
    start = time.perf_counter()
    result = func(*args)
    elapsed = time.perf_counter() - start
    return result, elapsed


def run_experiment_eps(
    n: int = 100, num_instances: int = 15, seed: int = 42,
) -> list[dict]:
    eps_values = [0.01, 0.02, 0.05, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0]
    results = []

    for inst in range(num_instances):
        items, W = generator.random_uniform(n, max_w=100, max_c=100, seed=seed + inst)
        (opt, _), dp_time = measure(knapsack_dp, items, W)
        if opt == 0:
            continue

        for eps in eps_values:
            (val, _), fptas_time = measure(knapsack_fptas, items, W, eps)
            results.append({
                "instance": inst,
                "n": n,
                "eps": eps,
                "opt": opt,
                "fptas_value": val,
                "ratio": val / opt if opt > 0 else 1.0,
                "dp_time": dp_time,
                "fptas_time": fptas_time,
            })

    return results


def run_experiment_n(
    eps: float = 0.1, max_n: int = 300, step: int = 30,
    num_instances: int = 5, seed: int = 42,
) -> list[dict]:
    results = []

    for n in range(step, max_n + 1, step):
        for inst in range(num_instances):
            items, W = generator.random_uniform(n, max_w=100, max_c=100, seed=seed + inst + n)

            (opt, _), dp_time = measure(knapsack_dp, items, W)
            (fptas_val, _), fptas_time = measure(knapsack_fptas, items, W, eps)
            (greedy_val, _), greedy_time = measure(knapsack_greedy, items, W)

            results.append({
                "n": n,
                "instance": inst,
                "eps": eps,
                "opt": opt,
                "fptas_value": fptas_val,
                "greedy_value": greedy_val,
                "fptas_ratio": fptas_val / opt if opt > 0 else 1.0,
                "greedy_ratio": greedy_val / opt if opt > 0 else 1.0,
                "dp_time": dp_time,
                "fptas_time": fptas_time,
                "greedy_time": greedy_time,
            })

    return results


def run_experiment_generators(
    n: int = 100, eps: float = 0.1, num_instances: int = 15, seed: int = 42,
) -> list[dict]:
    gen_funcs = {
        "uniform": lambda s: generator.random_uniform(n, max_w=100, max_c=100, seed=s),
        "correlated": lambda s: generator.correlated(n, max_w=100, noise=20, seed=s),
        "high_variance": lambda s: generator.high_variance(n, seed=s),
        "subset_sum": lambda s: generator.subset_sum_like(n, max_val=100, seed=s),
        "all_fit": lambda s: generator.trivial_all_fit(n, max_w=100, max_c=100, seed=s),
    }

    results = []
    for gen_name, gen_func in gen_funcs.items():
        for inst in range(num_instances):
            items, W = gen_func(seed + inst)

            (opt, _), dp_time = measure(knapsack_dp, items, W)
            (fptas_val, _), fptas_time = measure(knapsack_fptas, items, W, eps)
            (greedy_val, _), greedy_time = measure(knapsack_greedy, items, W)

            results.append({
                "generator": gen_name,
                "n": n,
                "instance": inst,
                "eps": eps,
                "opt": opt,
                "fptas_value": fptas_val,
                "greedy_value": greedy_val,
                "fptas_ratio": fptas_val / opt if opt > 0 else 1.0,
                "greedy_ratio": greedy_val / opt if opt > 0 else 1.0,
                "dp_time": dp_time,
                "fptas_time": fptas_time,
                "greedy_time": greedy_time,
            })

    return results


def save_csv(results: list[dict], filename: str):
    if not results:
        return
    os.makedirs(os.path.dirname(filename) or ".", exist_ok=True)
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)
    print(f"Saved {len(results)} rows to {filename}")


if __name__ == "__main__":
    print("=== Experiment 1: varying eps ===")
    res1 = run_experiment_eps()
    save_csv(res1, "results/experiment_eps.csv")

    print("\n=== Experiment 2: varying n ===")
    res2 = run_experiment_n()
    save_csv(res2, "results/experiment_n.csv")

    print("\n=== Experiment 3: different generators ===")
    res3 = run_experiment_generators()
    save_csv(res3, "results/experiment_generators.csv")

    print("\nDone!")
