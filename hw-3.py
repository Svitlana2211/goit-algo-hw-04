import random
import timeit
import sys

# Збільшуємо ліміт рекурсії для merge sort на великих масивах
sys.setrecursionlimit(10000)

# Алгоритм сортування вставками
def insertion_sort(arr):
    arr = arr.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

# Алгоритм сортування злиттям
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# Вбудоване сортування Python (Timsort)
def timsort(arr):
    return sorted(arr)

# Функція для вимірювання часу виконання
def measure_time(func, data):
    return timeit.timeit(lambda: func(data), number=1)

# Генерація тестових даних
def generate_datasets():
    sizes = [100, 1000, 5000]
    datasets = {}
    for size in sizes:
        datasets[f"random_{size}"] = [random.randint(0, 10000) for _ in range(size)]
    return datasets

# Основна функція
def main():
    datasets = generate_datasets()
    results = []

    for name, data in datasets.items():
        print(f"\nТестування на наборі: {name} (розмір: {len(data)})")

        # Обробляємо Insertion Sort тільки для масивів <= 1000
        if len(data) <= 1000:
            t_insertion = measure_time(insertion_sort, data)
            print(f"Insertion Sort: {t_insertion:.6f} секунд")
        else:
            t_insertion = None
            print("Insertion Sort: ❌ Пропущено (занадто повільно)")

        t_merge = measure_time(merge_sort, data)
        t_tim = measure_time(timsort, data)

        print(f"Merge Sort:     {t_merge:.6f} секунд")
        print(f"Timsort:        {t_tim:.6f} секунд")

        results.append({
            "dataset": name,
            "insertion": t_insertion,
            "merge": t_merge,
            "timsort": t_tim,
        })

    # Виведення загальної таблиці
    print("\nПідсумкова таблиця:\n")
    print(f"{'Dataset':<15} {'Insertion Sort':<20} {'Merge Sort':<15} {'Timsort':<10}")
    print("-" * 65)
    for r in results:
        ins = f"{r['insertion']:.6f} s" if r['insertion'] else "—"
        print(f"{r['dataset']:<15} {ins:<20} {r['merge']:.6f} s     {r['timsort']:.6f} s")

if __name__ == "__main__":
    main()
