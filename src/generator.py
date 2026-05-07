import random


def random_uniform(
    n: int, max_w: int = 1000, max_c: int = 1000, capacity_ratio: float = 0.5,
    seed: int | None = None,
) -> tuple[list[tuple[int, int]], int]:
    rng = random.Random(seed)
    items = [(rng.randint(1, max_w), rng.randint(1, max_c)) for _ in range(n)]
    W = int(capacity_ratio * sum(w for w, _ in items))
    return items, max(W, 1)


def correlated(
    n: int, max_w: int = 1000, noise: int = 100, capacity_ratio: float = 0.5,
    seed: int | None = None,
) -> tuple[list[tuple[int, int]], int]:
    rng = random.Random(seed)
    items = []
    for _ in range(n):
        w = rng.randint(1, max_w)
        c = max(1, w + rng.randint(-noise, noise))
        items.append((w, c))
    W = int(capacity_ratio * sum(w for w, _ in items))
    return items, max(W, 1)


def high_variance(
    n: int, capacity_ratio: float = 0.5, seed: int | None = None,
) -> tuple[list[tuple[int, int]], int]:
    rng = random.Random(seed)
    items = [(rng.randint(1, 100), rng.randint(1, 10)) for _ in range(n - 1)]
    expensive_w = rng.randint(50, 200)
    expensive_c = rng.randint(500, 1000)
    items.append((expensive_w, expensive_c))
    rng.shuffle(items)
    W = int(capacity_ratio * sum(w for w, _ in items))
    return items, max(W, 1)


def subset_sum_like(
    n: int, max_val: int = 1000, capacity_ratio: float = 0.5,
    seed: int | None = None,
) -> tuple[list[tuple[int, int]], int]:
    rng = random.Random(seed)
    items = []
    for _ in range(n):
        v = rng.randint(1, max_val)
        items.append((v, v))
    W = int(capacity_ratio * sum(w for w, _ in items))
    return items, max(W, 1)


def trivial_all_fit(
    n: int, max_w: int = 100, max_c: int = 100, seed: int | None = None,
) -> tuple[list[tuple[int, int]], int]:
    rng = random.Random(seed)
    items = [(rng.randint(1, max_w), rng.randint(1, max_c)) for _ in range(n)]
    W = sum(w for w, _ in items)
    return items, W


def trivial_none_fit(
    n: int, seed: int | None = None,
) -> tuple[list[tuple[int, int]], int]:
    rng = random.Random(seed)
    items = [(rng.randint(100, 1000), rng.randint(1, 100)) for _ in range(n)]
    W = min(w for w, _ in items) - 1
    return items, max(W, 0)
