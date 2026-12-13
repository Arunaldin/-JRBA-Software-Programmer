# AI-assisted (ChatGPT), checked by me
import random
import time
from algorithms import binary_search


def run_benchmark():
    random.seed(42)
    print(f"{'n':>10} {'x in list (s)':>16} {'binary_search (s)':>20} {'x in set (s)':>16}")
    for n in (1_000, 10_000, 100_000, 1_000_000):
        values = list(range(n))
        values_set = set(values)
        targets = [random.randrange(n) for _ in range(500)]

        start = time.perf_counter()
        for target in targets:
            target in values
        list_time = time.perf_counter() - start

        start = time.perf_counter()
        for target in targets:
            binary_search(values, target)
        binary_time = time.perf_counter() - start

        start = time.perf_counter()
        for target in targets:
            target in values_set
        set_time = time.perf_counter() - start

        print(f"{n:>10} {list_time:>16.6f} {binary_time:>20.6f} {set_time:>16.6f}")


if __name__ == "__main__":
    run_benchmark()
