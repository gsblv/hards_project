import csv
import os
from collections import defaultdict

import matplotlib.pyplot as plt
import numpy as np


def load_csv(filename: str) -> list[dict]:
    with open(filename, "r") as f:
        reader = csv.DictReader(f)
        rows = []
        for row in reader:
            parsed = {}
            for k, v in row.items():
                try:
                    parsed[k] = float(v)
                except ValueError:
                    parsed[k] = v
            rows.append(parsed)
    return rows


def plot_eps_vs_ratio(results: list[dict], outdir: str):
    by_eps = defaultdict(list)
    for r in results:
        by_eps[r["eps"]].append(r["ratio"])

    eps_vals = sorted(by_eps.keys())
    means = [np.mean(by_eps[e]) for e in eps_vals]
    mins = [np.min(by_eps[e]) for e in eps_vals]

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(eps_vals, means, "o-", label="Среднее отношение")
    ax.plot(eps_vals, mins, "s--", label="Минимальное отношение")
    ax.axhline(y=1.0, color="gray", linestyle=":", alpha=0.5)
    ax.set_xlabel("ε")
    ax.set_ylabel("FPTAS / OPT")
    ax.set_title("Качество приближения FPTAS в зависимости от ε")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(os.path.join(outdir, "eps_vs_ratio.png"), dpi=150)
    plt.close(fig)
    print(f"Saved eps_vs_ratio.png")


def plot_eps_vs_time(results: list[dict], outdir: str):
    by_eps = defaultdict(list)
    for r in results:
        by_eps[r["eps"]].append(r["fptas_time"])

    eps_vals = sorted(by_eps.keys())
    means = [np.mean(by_eps[e]) for e in eps_vals]

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(eps_vals, means, "o-")
    ax.set_xlabel("ε")
    ax.set_ylabel("Время (сек)")
    ax.set_title("Время работы FPTAS в зависимости от ε")
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(os.path.join(outdir, "eps_vs_time.png"), dpi=150)
    plt.close(fig)
    print(f"Saved eps_vs_time.png")


def plot_n_vs_time(results: list[dict], outdir: str):
    by_n = defaultdict(lambda: {"dp": [], "fptas": [], "greedy": []})
    for r in results:
        n = int(r["n"])
        by_n[n]["dp"].append(r["dp_time"])
        by_n[n]["fptas"].append(r["fptas_time"])
        by_n[n]["greedy"].append(r["greedy_time"])

    ns = sorted(by_n.keys())
    dp_means = [np.mean(by_n[n]["dp"]) for n in ns]
    fptas_means = [np.mean(by_n[n]["fptas"]) for n in ns]
    greedy_means = [np.mean(by_n[n]["greedy"]) for n in ns]

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(ns, dp_means, "o-", label="Точный ДП")
    ax.plot(ns, fptas_means, "s-", label="FPTAS (ε=0.1)")
    ax.plot(ns, greedy_means, "^-", label="Жадный")
    ax.set_xlabel("n (число предметов)")
    ax.set_ylabel("Время (сек)")
    ax.set_title("Время работы алгоритмов в зависимости от n")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(os.path.join(outdir, "n_vs_time.png"), dpi=150)
    plt.close(fig)
    print(f"Saved n_vs_time.png")


def plot_generators_comparison(results: list[dict], outdir: str):
    by_gen = defaultdict(lambda: {"fptas": [], "greedy": []})
    for r in results:
        gen = r["generator"]
        by_gen[gen]["fptas"].append(r["fptas_ratio"])
        by_gen[gen]["greedy"].append(r["greedy_ratio"])

    gens = sorted(by_gen.keys())
    x = np.arange(len(gens))
    width = 0.35

    fptas_means = [np.mean(by_gen[g]["fptas"]) for g in gens]
    greedy_means = [np.mean(by_gen[g]["greedy"]) for g in gens]

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(x - width / 2, fptas_means, width, label="FPTAS")
    ax.bar(x + width / 2, greedy_means, width, label="Жадный")
    ax.set_xticks(x)
    ax.set_xticklabels(gens, rotation=15)
    ax.set_ylabel("Среднее отношение к OPT")
    ax.set_title("Сравнение алгоритмов на разных типах данных")
    ax.legend()
    ax.set_ylim(0.5, 1.05)
    ax.grid(True, alpha=0.3, axis="y")
    fig.tight_layout()
    fig.savefig(os.path.join(outdir, "generators_comparison.png"), dpi=150)
    plt.close(fig)
    print(f"Saved generators_comparison.png")


if __name__ == "__main__":
    outdir = "../report/figures"
    os.makedirs(outdir, exist_ok=True)

    if os.path.exists("results/experiment_eps.csv"):
        data = load_csv("results/experiment_eps.csv")
        plot_eps_vs_ratio(data, outdir)
        plot_eps_vs_time(data, outdir)

    if os.path.exists("results/experiment_n.csv"):
        data = load_csv("results/experiment_n.csv")
        plot_n_vs_time(data, outdir)

    if os.path.exists("results/experiment_generators.csv"):
        data = load_csv("results/experiment_generators.csv")
        plot_generators_comparison(data, outdir)

    print("Done!")
