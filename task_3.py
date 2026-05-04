import random
import timeit


def insertion_sort(arr):
    result = arr.copy()

    for i in range(1, len(result)):
        key = result[i]
        j = i - 1

        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1

        result[j + 1] = key

    return result

def merge_sort(arr):
    if len(arr) <= 1:
        return arr.copy()

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    merged = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])

    return merged

def generate_test_data(size):
    random_data = [random.randint(0, 100000) for _ in range(size)]
    sorted_data = sorted(random_data)
    reversed_data = sorted(random_data, reverse=True)

    return {
        "Random data": random_data,
        "Sorted data": sorted_data,
        "Reversed data": reversed_data,
    }


def measure_time(sort_function, data, repeat=3):
    return timeit.timeit(lambda: sort_function(data), number=repeat) / repeat

def timsort(data):
    return sorted(data)


def main():
    sizes = [100, 1000, 5000]

    for size in sizes:
        print(f"\n{'=' * 50}")
        print(f"Array size: {size}")
        print(f"{'=' * 50}")

        datasets = generate_test_data(size)

        for dataset_name, data in datasets.items():
            print(f"\n{dataset_name}:")

            insertion_time = measure_time(insertion_sort, data)
            merge_time = measure_time(merge_sort, data)
            timsort_time = measure_time(timsort, data)

            print(f"Insertion Sort: {insertion_time:.6f} seconds")
            print(f"Merge Sort:     {merge_time:.6f} seconds")
            print(f"Timsort:        {timsort_time:.6f} seconds")


if __name__ == "__main__":
    main()
