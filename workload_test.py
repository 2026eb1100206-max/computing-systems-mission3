"""
Mission 3 - Option 1: Does workload affect performance?

This program sorts lists of random numbers with bubble sort at four
workload sizes, times each run, repeats every size 3 times, and saves
the results to results.csv.

How to run (in Command Prompt, inside this folder):
    python workload_test.py
"""

import csv
import platform
import random
import time

SIZES = [1000, 2000, 4000, 8000]   # small, medium, large, extra large
REPEATS = 3                        # run each size 3 times and take the average
SEED = 42                          # same random numbers every time -> fair test


def bubble_sort(numbers):
    """Classic bubble sort: compares neighbours and swaps them if needed."""
    data = numbers[:]              # work on a copy, keep the original unchanged
    n = len(data)
    for i in range(n):
        for j in range(n - 1 - i):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
    return data


def main():
    print("Environment (this shows where the code actually ran):")
    print("  Python   :", platform.python_version())
    print("  OS       :", platform.platform())
    print("  Processor:", platform.processor())
    print()

    results = []
    for size in SIZES:
        random.seed(SEED)
        numbers = [random.randint(0, 1_000_000) for _ in range(size)]

        times = []
        for run in range(1, REPEATS + 1):
            start = time.perf_counter()
            sorted_numbers = bubble_sort(numbers)
            elapsed = time.perf_counter() - start
            assert sorted_numbers == sorted(numbers), "Sort result is wrong!"
            times.append(elapsed)
            print(f"Size {size:>5} | run {run} | {elapsed:.3f} s")

        average = sum(times) / len(times)
        results.append([size] + [round(t, 3) for t in times] + [round(average, 3)])
        print(f"Size {size:>5} | AVERAGE {average:.3f} s\n")

    # How much slower each size is compared with the previous one
    print("Size   | Average (s) | Slower than previous size by")
    print("-------+-------------+-----------------------------")
    previous = None
    for row in results:
        size, average = row[0], row[-1]
        ratio = f"{average / previous:.2f}x" if previous else "-"
        print(f"{size:<6} | {average:<11.3f} | {ratio}")
        previous = average

    with open("results.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["size", "run1_s", "run2_s", "run3_s", "average_s"])
        writer.writerows(results)
    print("\nSaved results to results.csv")


if __name__ == "__main__":
    main()
