"""
Workload size vs execution time (Computing Systems, Mission 3, Option 1)

Task A: sum of squares using a plain Python loop (CPU bound, linear work)
Task B: build a list of random integers and sort it (uses memory, n log n work)

Each size is run REPEATS times. We report the minimum and the average.
Results are also saved to results.csv
"""
import time
import random
import sys
import platform

REPEATS = 5
SIZES_A = [1_000_000, 5_000_000, 20_000_000]
SIZES_B = [100_000, 500_000, 2_000_000]


def task_a(n):
    total = 0
    for i in range(n):
        total += i * i
    return total


def task_b(n):
    random.seed(42)  # same data every run so runs are comparable
    data = [random.randint(0, 1_000_000) for _ in range(n)]
    data.sort()
    return data[0]


def measure(func, n):
    times = []
    for _ in range(REPEATS):
        start = time.perf_counter()
        func(n)
        end = time.perf_counter()
        times.append(end - start)
    return min(times), sum(times) / len(times)


def main():
    print("Python", sys.version.split()[0], "|", platform.platform(), "|", platform.machine())
    rows = []
    for name, func, sizes in [("A_loop_sum", task_a, SIZES_A), ("B_sort", task_b, SIZES_B)]:
        print("\nTask", name)
        print(f"{'size':>12} {'min (s)':>10} {'avg (s)':>10}")
        for n in sizes:
            best, avg = measure(func, n)
            print(f"{n:>12,} {best:>10.4f} {avg:>10.4f}")
            rows.append((name, n, round(best, 4), round(avg, 4)))
    with open("results.csv", "w") as f:
        f.write("task,size,min_seconds,avg_seconds\n")
        for r in rows:
            f.write(",".join(str(x) for x in r) + "\n")
    print("\nSaved results.csv")


if __name__ == "__main__":
    main()
