import random
import time
import numpy as np

def deterministic_quick_sort(arr):
    if len(arr) <= 1:
        return arr
    else:
        pivot = arr[len(arr) // 2]
        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]
        return deterministic_quick_sort(left) + middle + deterministic_quick_sort(right)

def randomized_quick_sort(arr):
    if len(arr) <= 1:
        return arr
    else:
        pivot = random.choice(arr)
        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]
        return randomized_quick_sort(left) + middle + randomized_quick_sort(right)

def measure_time(sort_func, arr, repeats=5):
    times = []
    for _ in range(repeats):
        arr_copy = arr.copy()
        start = time.perf_counter()
        sort_func(arr_copy)
        end = time.perf_counter()
        times.append(end - start)
    return sum(times) / repeats

def run_experiment():
    sizes = [10_000, 50_000, 100_000, 500_000]
    results = []

    for size in sizes:
        print(f"\n🔍 Testing size: {size}")
        base_array = np.random.randint(0, 1_000_000, size).tolist()

        time_deterministic = measure_time(deterministic_quick_sort, base_array)
        time_randomized = measure_time(randomized_quick_sort, base_array)

        results.append((size, time_deterministic, time_randomized))

        print(f"  Deterministic QuickSort: {time_deterministic:.4f} sec")
        print(f"  Randomized QuickSort:    {time_randomized:.4f} sec")

    return results

if __name__ == "__main__":
    final_results = run_experiment()
